"""
Wants and fears: the character always has one of each (data/wishes.py).
After the day's event, a want can come true and a fear can come true or
be beaten. Each new day lets go of an old want, lets an old fear fade,
and rolls new ones where needed.
"""

import random
from collections.abc import Sequence

import database

from .data.constants import (
    DAYS_TO_FORGET_FEAR,
    DAYS_TO_LET_WANT_GO,
    FEAR_CAME_TRUE,
    FEAR_CONQUERED,
    WANT_GRANTED,
    WANT_MISSED,
)
from .data.wishes import FEARS, WANTS
from .options import meets_conditions
from .types import (
    Character,
    DayReport,
    Upkeep,
    Wish,
    WishChange,
    WishEnding,
    WishKind,
    WishKindRules,
    WishOutcome,
)

# Each kind of wish: every wish of that kind, and how long one lasts.
KINDS: dict[WishKind, WishKindRules] = {
    "want": WishKindRules(wishes=WANTS, days_to_last=DAYS_TO_LET_WANT_GO),
    "fear": WishKindRules(wishes=FEARS, days_to_last=DAYS_TO_FORGET_FEAR),
}

# Each way a wish can end: its title, and what it does to the character.
ENDINGS: dict[WishOutcome, WishEnding] = {
    "granted": WishEnding(title="Dream come true", changes=WANT_GRANTED),
    "missed": WishEnding(title="Let it go", changes=WANT_MISSED),
    "came_true": WishEnding(title="Worst fear came true", changes=FEAR_CAME_TRUE),
    "conquered": WishEnding(title="Fear conquered", changes=FEAR_CONQUERED),
    "faded": WishEnding(title="Fear faded", changes={}),
    "new": WishEnding(title="New", changes={}),
}


def wish_of(kind: WishKind, wish_id: str) -> Wish:
    return KINDS[kind].wishes[wish_id]


def current_wishes(character: Character) -> list[tuple[WishKind, str, Wish, int]]:
    """The current want and fear as (kind, wish id, wish, days left counting today)."""

    saved = database.get_wishes()
    wishes: list[tuple[WishKind, str, Wish, int]] = []

    for kind, rules in KINDS.items():
        if kind not in saved:
            continue

        wish_id, last_day = saved[kind]

        if wish_id in rules.wishes:
            days_left = last_day - character["day"] + 1
            wishes.append((kind, wish_id, rules.wishes[wish_id], days_left))

    return wishes


def feared_at_home(character: Character) -> list[Upkeep]:
    """The nightly cost of living with what the character is afraid of."""

    flags = character.get("flags", [])
    return [
        ("Your fear is living with you", dict(cost))
        for _, _, wish, _ in current_wishes(character)
        for flag, cost in wish.get("lives_with", {}).items()
        if flag in flags
    ]


def wish_categories() -> set[str]:
    """Event categories that could make the current want or fear happen."""

    return {
        category
        for kind, (wish_id, _) in database.get_wishes().items()
        if wish_id in KINDS[kind].wishes
        for category in wish_of(kind, wish_id)["categories"]
    }


def check_wishes(report: DayReport) -> list[WishChange]:
    """
    After the day's event: did the want come true, or the fear come true
    or get beaten? Gives the rewards (or penalties) and returns what
    happened.
    """

    happened: list[WishChange] = []

    for kind, (wish_id, _) in database.get_wishes().items():
        if wish_id not in KINDS[kind].wishes:
            continue

        wish = wish_of(kind, wish_id)
        outcome: WishOutcome | None = None

        if kind == "want" and wish["came_true"](report):
            outcome = "granted"
        elif kind == "fear" and wish.get("conquered", lambda r: False)(report):
            outcome = "conquered"
        elif kind == "fear" and wish["came_true"](report):
            outcome = "came_true"

        if outcome:
            database.end_wish(kind, outcome)
            database.update_character(ENDINGS[outcome].changes)
            happened.append(WishChange(kind, wish_id, outcome))

    return happened


def refresh_wishes(avoid: Sequence[WishChange] = ()) -> list[WishChange]:
    """
    At the start of a day: let go of a want that ran out of days (or no
    longer fits, like wanting to marry after a break-up), let an old
    fear fade, and roll a new want or fear where there's none. avoid is
    today's endings, so the same wish doesn't come straight back.
    Returns what happened.
    """

    character = database.get_character()
    current = database.get_wishes()
    happened: list[WishChange] = []

    for kind, rules in KINDS.items():
        if kind in current:
            wish_id, last_day = current[kind]
            known = wish_id in rules.wishes
            fits = known and meets_conditions(rules.wishes[wish_id].get("conditions"), character)

            if known and fits and last_day >= character["day"]:
                continue

            outcome: WishOutcome = "missed" if kind == "want" else "faded"
            database.end_wish(kind, outcome)

            # Only a want that simply ran out of time disappoints.
            if known and fits:
                database.update_character(ENDINGS[outcome].changes)
                happened.append(WishChange(kind, wish_id, outcome))

        recent = {
            wish_change.wish_id for wish_change in [*avoid, *happened] if wish_change.kind == kind
        }
        choices = [
            wish_id
            for wish_id, wish in rules.wishes.items()
            if wish_id not in recent and meets_conditions(wish.get("conditions"), character)
        ]

        if choices:
            wish_id = random.choice(choices)
            database.start_wish(kind, wish_id, character["day"] + rules.days_to_last - 1)
            happened.append(WishChange(kind, wish_id, "new"))

    return happened


def wish_line(wish_change: WishChange) -> str:
    """What happened to a want or fear, in a line."""

    wish = wish_of(wish_change.kind, wish_change.wish_id)
    ending = ENDINGS[wish_change.outcome]
    noun = "want" if wish_change.kind == "want" else "fear"
    text = f"{wish['emoji']} {ending.title}: *{wish['text']}*"

    if wish_change.outcome == "new":
        text = f"{wish['emoji']} New {noun}: *{wish['text']}*"

    if ending.changes:
        text += (
            " (" + ", ".join(f"{stat} {amount:+d}" for stat, amount in ending.changes.items()) + ")"
        )

    return text


def wishes_text(character: Character) -> str:
    """The current want and fear with the days left, in a line each."""

    return "\n".join(
        f"{wish['emoji']} {wish['text']}" + (f" ({days}d left)" if kind == "want" else "")
        for kind, _, wish, days in current_wishes(character)
    )
