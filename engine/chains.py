"""
Chains of events that a card declares for itself. A card says what it
follows on from, and the engine books it for a later day when that
happens, so a writer can add part three of a story without touching
part two.

    "after": {"event": "heist_the_crew", "option": "recruit_dennis",
              "outcome": "win", "in_days": 1}

"event" is the card it follows; "option" (its key) and "outcome" (a
word from engine/data/past.py) are optional, so leaving them out means
any option and any outcome. "in_days" is how long to wait: a number, or
[least, most] for a random wait (default 1). Give a list of these to
follow on from any of several things. A card with "after" is never drawn
at random: it only happens when booked. Its own conditions still have to
hold on the day, like any follow-up.
"""

import random
from typing import Any

import database
from events import EVENTS

from .data.past import OUTCOME_WORDS
from .past import past_rule_problems
from .types import Event, Option, Trigger

TRIGGER_FIELDS = {"event", "option", "outcome", "in_days"}


def triggers_of(event: Event) -> list[Trigger]:
    """A card's "after", as a list (it may be one trigger or several)."""

    after = event.get("after")

    if after is None:
        return []

    return [after] if isinstance(after, dict) else list(after)


def _index(cards: list[Event]) -> dict[str, list[tuple[Event, Trigger]]]:
    """The cards that follow on from each event: {event id: [(card, trigger)]}."""

    followers: dict[str, list[tuple[Event, Trigger]]] = {}

    for card in cards:
        for trigger in triggers_of(card):
            followers.setdefault(trigger["event"], []).append((card, trigger))

    return followers


# Found once, when the cards load.
_FOLLOWERS = _index(EVENTS)


def follows_option(event_id: str, option_key: str | None) -> bool:
    """Can another card follow on from this option, on some result of it?"""

    return any(
        trigger.get("option") in (None, option_key) for _, trigger in _FOLLOWERS.get(event_id, [])
    )


def _matches(trigger: Trigger, option_key: str | None, outcome: str) -> bool:
    if "option" in trigger and trigger["option"] != option_key:
        return False

    if "outcome" in trigger:
        words = [trigger["outcome"]] if isinstance(trigger["outcome"], str) else trigger["outcome"]
        return any(outcome in OUTCOME_WORDS[word] for word in words)

    return True


def _wait_days(trigger: Trigger) -> int:
    wait = trigger.get("in_days", 1)

    if isinstance(wait, list):
        return random.randint(wait[0], wait[1])

    return int(wait)


def book_chain_events(
    event_id: str, option: Option, outcome: str, day: int
) -> list[tuple[str, int]]:
    """
    Book every card that follows on from what just happened (this event,
    this option, this outcome), skipping any already booked for a later
    day. Returns what was booked as (event id, day).
    """

    booked: list[tuple[str, int]] = []
    waiting = {scheduled_id for scheduled_id, _ in database.get_scheduled()}

    for card, trigger in _FOLLOWERS.get(event_id, []):
        if card["id"] in waiting or not _matches(trigger, option.get("key"), outcome):
            continue

        booked_day = day + _wait_days(trigger)
        database.schedule_event(card["id"], booked_day)
        waiting.add(card["id"])
        booked.append((card["id"], booked_day))

    return booked


def chain_problems(event: Event) -> list[str]:
    """Mistakes in a card's "after" (empty if none)."""

    after = event.get("after")

    if after is None:
        return []

    problems: list[str] = []

    if not isinstance(after, (dict, list)) or not all(
        isinstance(trigger, dict) for trigger in triggers_of(event)
    ):
        return ['after: must be like {"event": "some_card_id", "outcome": "win"}']

    for trigger in triggers_of(event):
        where = "after"

        for field in trigger.keys() - TRIGGER_FIELDS:
            problems.append(
                f"{where}: unknown field '{field}' (use {', '.join(sorted(TRIGGER_FIELDS))})"
            )

        if "event" not in trigger:
            problems.append(f"{where}: needs an 'event' (the card this one follows)")
            continue

        if trigger["event"] == event["id"]:
            problems.append(f"{where}: a card can't follow itself")

        problems += past_rule_problems(
            where, {key: value for key, value in trigger.items() if key != "in_days"}
        )

        wait: Any = trigger.get("in_days", 1)

        if isinstance(wait, int) and not isinstance(wait, bool):
            valid = wait >= 1
        else:
            valid = (
                isinstance(wait, list)
                and len(wait) == 2
                and all(isinstance(day, int) for day in wait)
                and 1 <= wait[0] <= wait[1]
            )

        if not valid:
            problems.append(
                f"{where}: in_days must be a number of days (1 or more), or [least, most]"
            )

    if event.get("followup_only") is False:
        problems.append("a card with 'after' only happens when booked: drop followup_only: False")

    return problems
