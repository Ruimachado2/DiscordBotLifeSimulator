"""
A town that moves without you (data/town_ties.py): overnight, two of the
townsfolk may make friends, fall out or start courting, whether or not
the character is involved. The news turns up in the day's results.
"""

import random
from typing import Any

import database

from .data.cast import CAST
from .data.emojis import EMOJI
from .data.town_ties import (
    CHANGED_TIE_NEWS,
    NEW_TIE_NEWS,
    NEW_TIE_WEIGHTS,
    TIE_PLACEHOLDERS,
    TOWN_FOLK,
    TOWN_NEWS_CHANCE,
    TOWN_TIES_MAX,
)
from .types import Character, DayReport

# Cast members who have left for good take no part (cast.py).
_LEFT = ("gone", "frog")


def _folk() -> list[str]:
    cast = database.get_cast()
    return [r for r in TOWN_FOLK if cast.get(r, {}).get("met") not in _LEFT]


def _names(first: str, second: str) -> dict[str, str]:
    return {"a": CAST[first]["name"], "b": CAST[second]["name"]}


def update_town(report: DayReport, character_after: Character) -> list[str]:
    """A night in town. Returns the news, if anything happened."""

    if random.random() >= TOWN_NEWS_CHANCE:
        return []

    folk = _folk()
    ties = {(a, b): tie for a, b, tie in database.get_town_ties() if a in folk and b in folk}
    first, second = sorted(random.sample(folk, 2))

    # With the town full of goings-on, something old moves on instead.
    if len(ties) >= TOWN_TIES_MAX and (first, second) not in ties:
        first, second = random.choice(list(ties))

    tie = ties.get((first, second))
    names = _names(first, second)

    if tie is None:
        kinds = list(NEW_TIE_WEIGHTS)
        tie = random.choices(kinds, weights=[NEW_TIE_WEIGHTS[k] for k in kinds])[0]
        database.set_town_tie(first, second, tie, character_after["day"])
        line = random.choice(NEW_TIE_NEWS[tie])
    else:
        becomes, line = CHANGED_TIE_NEWS[tie]

        if becomes:
            database.set_town_tie(first, second, becomes, character_after["day"])
        else:
            database.drop_town_tie(first, second)

    return [f"{EMOJI.TOWN_NEWS} {line.format(**names)}"]


def town_values() -> dict[str, str]:
    """{feud_a}, {couple_b}...: the oldest tie of each kind."""

    values: dict[str, str] = {}

    for first, second, tie in database.get_town_ties():
        key = TIE_PLACEHOLDERS[tie]

        if f"{key}_a" not in values:
            names = _names(first, second)
            values[f"{key}_a"], values[f"{key}_b"] = names["a"], names["b"]

    return values


def town_problems(rule: Any) -> list[str]:
    """Why a "town" condition isn't met (empty if it is)."""

    ties = [tie for _, _, tie in database.get_town_ties()]
    return [
        f"town needs {limits.get('min', 1)} {kind}"
        for kind, limits in rule.items()
        if ties.count(kind) < limits.get("min", 1)
    ]
