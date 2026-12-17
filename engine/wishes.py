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
from .types import Changes, Character, DayReport, Wish, WishChange, WishKind, WishOutcome

# Each kind: its table, how long one lasts, and what each ending does.
KINDS: dict[WishKind, tuple[dict[str, Wish], int]] = {
    "want": (WANTS, DAYS_TO_LET_WANT_GO),
    "fear": (FEARS, DAYS_TO_FORGET_FEAR),
}

ENDINGS: dict[WishOutcome, tuple[str, Changes]] = {
    "granted": ("Dream come true", WANT_GRANTED),
    "missed": ("Let it go", WANT_MISSED),
    "came_true": ("Worst fear came true", FEAR_CAME_TRUE),
    "conquered": ("Fear conquered", FEAR_CONQUERED),
    "faded": ("Fear faded", {}),
    "new": ("New", {}),
}


def wish_of(kind: WishKind, wish_id: str) -> Wish:
    return KINDS[kind][0][wish_id]


def current_wishes(character: Character) -> list[tuple[WishKind, str, Wish, int]]:
    """The current want and fear as (kind, wish id, wish, days left counting today)."""

    wishes = database.get_wishes()

    return [
        (
            kind,
            wishes[kind][0],
            wish_of(kind, wishes[kind][0]),
            wishes[kind][1] - character["day"] + 1,
        )
        for kind in KINDS
        if kind in wishes and wishes[kind][0] in KINDS[kind][0]
    ]


def wish_categories() -> set[str]:
    """Event categories that could make the current want or fear happen."""

    return {
        category
        for kind, (wish_id, _) in database.get_wishes().items()
        if wish_id in KINDS[kind][0]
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
        if wish_id not in KINDS[kind][0]:
            continue

        wish = wish_of(kind, wish_id)
        outcome: WishOutcome | None = None

        if kind == "want" and wish["check"](report):
            outcome = "granted"
        elif kind == "fear" and wish.get("conquer", lambda r: False)(report):
            outcome = "conquered"
        elif kind == "fear" and wish["check"](report):
            outcome = "came_true"

        if outcome:
            database.end_wish(kind, outcome)
            database.update_character(ENDINGS[outcome][1])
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

    for kind, (table, days) in KINDS.items():
        if kind in current:
            wish_id, last_day = current[kind]
            known = wish_id in table
            fits = known and meets_conditions(table[wish_id].get("conditions"), character)

            if known and fits and last_day >= character["day"]:
                continue

            outcome: WishOutcome = "missed" if kind == "want" else "faded"
            database.end_wish(kind, outcome)

            # Only a want that simply ran out of time disappoints.
            if known and fits:
                database.update_character(ENDINGS[outcome][1])
                happened.append(WishChange(kind, wish_id, outcome))

        recent = {
            wish_change.wish_id for wish_change in [*avoid, *happened] if wish_change.kind == kind
        }
        choices = [
            wish_id
            for wish_id, wish in table.items()
            if wish_id not in recent and meets_conditions(wish.get("conditions"), character)
        ]

        if choices:
            wish_id = random.choice(choices)
            database.start_wish(kind, wish_id, character["day"] + days - 1)
            happened.append(WishChange(kind, wish_id, "new"))

    return happened


def wish_line(wish_change: WishChange) -> str:
    """What happened to a want or fear, in a line."""

    wish = wish_of(wish_change.kind, wish_change.wish_id)
    title, changes = ENDINGS[wish_change.outcome]
    noun = "want" if wish_change.kind == "want" else "fear"
    text = f"{wish['emoji']} {title}: *{wish['text']}*"

    if wish_change.outcome == "new":
        text = f"{wish['emoji']} New {noun}: *{wish['text']}*"

    if changes:
        text += " (" + ", ".join(f"{stat} {amount:+d}" for stat, amount in changes.items()) + ")"

    return text


def wishes_text(character: Character) -> str:
    """The current want and fear with the days left, in a line each."""

    return "\n".join(
        f"{wish['emoji']} {wish['text']}" + (f" ({days}d left)" if kind == "want" else "")
        for kind, _, wish, days in current_wishes(character)
    )
