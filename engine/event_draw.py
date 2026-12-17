"""
Choosing the day's event: what can happen, follow-ups that are due,
and the weighted draw.
"""

import random
from collections.abc import Container, Iterable, Mapping

import database
from events import EVENTS, get_event

from .crossovers import crossover_weights
from .data.constants import (
    CATEGORY_RECENT_DAYS,
    CATEGORY_RECENT_FACTOR,
    RECENT_EVENTS_BLOCKED,
    REPEAT_MIN_FACTOR,
    REPEAT_WINDOW_DAYS,
    STAGE_IDS,
    WISH_EXTRA_WEIGHT,
)
from .dates import current_season
from .effects import traits_of
from .meltdowns import meltdown_event
from .menus import menu_of
from .mutations import can_mutate
from .options import meets_conditions, real_options, unmet_conditions
from .personality import personality_weight
from .places import fits_place, is_home
from .stages import fits_age, fits_form, stage_of
from .types import Character, Event
from .wanted import ambush_event
from .wishes import wish_categories


def past_event_ids() -> set[str]:
    """Ids of every event that has already happened."""

    ids: set[str] = set()

    for event_id, title in database.get_past_events():
        if event_id:
            ids.add(event_id)
        else:
            # Saved before ids were recorded: match by title.
            ids.update(e["id"] for e in EVENTS if e["title"] == title)

    return ids


def recent_event_titles() -> set[str]:
    history = database.get_history()
    return {item["event_title"] for item in history[:RECENT_EVENTS_BLOCKED]}


def recent_draws(character: Character) -> dict[str, int]:
    """{event_id: days since it happened} for the last REPEAT_WINDOW_DAYS."""

    day = character["day"]
    return {
        event_id: day - last
        for event_id, last in database.get_recent_days(day - REPEAT_WINDOW_DAYS).items()
    }


def repeat_factor(event: Event, recent: Mapping[str, int]) -> float:
    """
    How much less likely a recent event is: REPEAT_MIN_FACTOR the day after,
    back to normal at the end of REPEAT_WINDOW_DAYS. Recent categories too.
    """

    factor = 1.0
    days = recent.get(event["id"])

    if days is not None:
        factor *= REPEAT_MIN_FACTOR + (1 - REPEAT_MIN_FACTOR) * min(1, days / REPEAT_WINDOW_DAYS)

    categories = set()

    for event_id, ago in recent.items():
        seen = get_event(event_id)

        if seen and ago <= CATEGORY_RECENT_DAYS:
            categories.add(seen.get("category"))

    if event.get("category") in categories:
        factor *= CATEGORY_RECENT_FACTOR

    return factor


def event_blockers(event: Event, character: Character, happened: set[str]) -> list[str]:
    """
    Readable reasons why an event can't happen right now (ignoring the
    recent-repeat rule); empty if it can.
    """

    reasons: list[str] = []

    if menu_of(event):
        reasons.append(f"part of the {menu_of(event)} menu: players pick it themselves")

    if event.get("meltdown"):
        reasons.append("only happens as a stress meltdown")

    if event.get("ambush"):
        reasons.append(f"only happens as an ambush while wanted by {event['ambush']}")

    if not fits_age(event, character["age"]):
        allowed = "/".join(event.get("stages") or STAGE_IDS)
        reasons.append(
            f"age {character['age']} ({stage_of(character['age']).id}) "
            f"not in {allowed}"
            + (
                f" ages {event.get('min_age', '')}-{event.get('max_age', '')}"
                if "min_age" in event or "max_age" in event
                else ""
            )
        )

    if not fits_form(event, character):
        reasons.append(f"not for a {character['form']}")

    if event.get("category") == "mutations" and not can_mutate(character):
        reasons.append(f"a {character['form']} can't mutate")

    if not fits_place(event, character):
        reasons.append(
            f"happens in {event.get('place', 'home')}, the character is in "
            f"{character.get('place', 'home')}"
        )

    reasons += unmet_conditions(event.get("conditions"), character)

    options = len(real_options(event, character))

    if options < 2:
        reasons.append(f"only {options} option(s) available")

    if event.get("once") and event["id"] in happened:
        reasons.append("already happened (once)")

    if not fits_season(event):
        reasons.append(f"only in season '{event['season']}'")

    return reasons


def fits_season(event: Event) -> bool:
    """A seasonal card ("season": "spooky") only happens in its season."""

    if "season" not in event:
        return True

    season = current_season()
    return season is not None and season["id"] == event["season"]


def can_happen(event: Event, character: Character, happened: set[str]) -> bool:
    """Same rules as event_blockers, but stops at the first one that fails."""

    return (
        not menu_of(event)
        and fits_age(event, character["age"])
        and fits_form(event, character)
        and fits_place(event, character)
        and fits_season(event)
        and not (event.get("once") and event["id"] in happened)
        and meets_conditions(event.get("conditions"), character)
        and len(real_options(event, character)) >= 2
    )


def due_followup(
    character: Character, happened: set[str], scheduled: Iterable[tuple[str, int]]
) -> Event | None:
    """The first scheduled follow-up that is due and can happen, if any."""

    for event_id, day in scheduled:
        if day > character["day"]:
            break

        event = get_event(event_id)

        if event and can_happen(event, character, happened):
            return event

    return None


def eligible_events(
    character: Character,
    happened: set[str],
    recent_titles: set[str],
    scheduled: Iterable[tuple[str, int]] = (),
) -> tuple[list[Event], str]:
    """
    The events that could be picked today, and which rule produced the
    list: "follow-up", "normal", "allowing repeats" or "fallback".
    A follow-up that is due always comes first.
    """

    followup = due_followup(character, happened, scheduled)

    if followup:
        return [followup], "follow-up"

    possible = [
        event
        for event in EVENTS
        if not event.get("followup_only")
        and not event.get("meltdown")
        and not event.get("ambush")
        and can_happen(event, character, happened)
    ]

    fresh = [e for e in possible if e["title"] not in recent_titles]

    if fresh:
        return fresh, "normal"

    if possible:
        return possible, "allowing repeats"

    # Nothing fits: fall back to any ordinary event that still has
    # at least two options the character can pick.
    fallback = [
        event
        for event in EVENTS
        if not event.get("conditions")
        and fits_form(event, character)
        and fits_place(event, character)
        and not event.get("followup_only")
        and not event.get("meltdown")
        and not event.get("ambush")
        and not menu_of(event)
        and not event.get("once")
        and len(real_options(event, character)) >= 2
    ]

    return fallback, "fallback"


def days_in_form(character: Character) -> int:
    """How many days the character has been in their current form."""

    return character["day"] - character.get("form_day", 1)


def event_weight(
    event: Event,
    character: Character,
    wished: Container[str] = (),
    boosts: Mapping[str, float] | None = None,
    recent: Mapping[str, int] | None = None,
) -> float:
    """
    How likely an event is to be drawn. "weight_grows" adds weight for
    every 10 days in the current form: vampire hunters close in. wished
    is the categories that could make the want or fear happen
    (wish_categories()): they're likelier. recent is recent_draws(): events
    and categories seen lately are less likely (repeat_factor()).
    """

    weight: float = event.get("weight", 1)

    if "weight_grows" in event:
        weight += event["weight_grows"] * days_in_form(character) / 10

    weight *= personality_weight(event, character)

    for _, trait in traits_of(character):
        weight *= 1 + trait.get("categories", {}).get(event.get("category"), 0)

    # Crossovers (crossovers.py); boosts is crossover_weights(), passed in
    # when weighing many events at once.
    if boosts is None:
        boosts = crossover_weights(character)
    weight *= boosts.get(event.get("category", ""), 1)

    if event.get("category") in wished:
        weight *= 1 + WISH_EXTRA_WEIGHT

    season = current_season()

    if season:
        weight *= season["categories"].get(event.get("category"), 1)

    if recent:
        weight *= repeat_factor(event, recent)

    return weight


def choose_event(character: Character | None = None, exclude: Container[str] = ()) -> Event:
    """Draw today's event. exclude: ids not to draw (vetoed today)."""

    if character is None:
        character = database.get_character()

    # High stress can snap: a meltdown replaces the day's event (at home:
    # meltdown cards are about home life).
    meltdown = meltdown_event(character) if is_home(character) else None

    if meltdown and meltdown["id"] not in exclude:
        return meltdown

    # Someone the character wronged may catch up with them (wanted.py).
    ambush = ambush_event(character) if is_home(character) else None

    if ambush and ambush["id"] not in exclude:
        return ambush

    eligible, _ = eligible_events(
        character, past_event_ids(), recent_event_titles(), database.get_scheduled()
    )
    eligible = [e for e in eligible if e["id"] not in exclude] or eligible

    wished = wish_categories()
    boosts = crossover_weights(character)
    recent = recent_draws(character)
    weights = [event_weight(event, character, wished, boosts, recent) for event in eligible]

    return random.choices(eligible, weights=weights)[0]
