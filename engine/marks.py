"""
Lasting marks: what the channel keeps choosing changes who the character
is. Every stat settles back towards a resting point each night; choices
that push a stat far enough one way move that resting point for the rest
of the life. Numbers and words are in data/marks.py.
"""

import database

from .conditional_stats import stat_is_active
from .data.constants import STAT_DRIFT
from .data.emojis import EMOJI
from .data.marks import (
    HARMFUL_WHEN_HIGH,
    MARK_SHIFT,
    MARK_SHIFT_MAX,
    MARK_SHIFT_MAX_HARMFUL,
    MARKS,
    POINTS_TO_GET_MARK,
    TYPICAL_CHANGE_PER_DAY,
)
from .helpers import stat_value
from .types import Character


def mark_shifts() -> dict[str, int]:
    """{stat: how far its resting point has moved}, only for marked stats."""

    return {stat: shift for stat, (_, shift) in database.get_marks().items() if shift}


def note_marks(before: Character, after: Character) -> list[str]:
    """
    Count how far a choice moved each stat (before and after are the
    character either side of its effects) and move any resting point that
    has been pushed far enough. Returns what to tell the players.
    """

    news = []

    for stat in MARKS:
        change = stat_value(after, stat) - stat_value(before, stat)

        if change and stat_is_active(stat, before):
            news += _push(stat, change)

    return news


def fade_marks(character: Character) -> list[str]:
    """Each night the usual day's push is taken off, so only unusual lives are marked."""

    news = []

    for stat in MARKS:
        if stat_is_active(stat, character):
            news += _push(stat, -TYPICAL_CHANGE_PER_DAY[stat])

    return news


def _push(stat: str, change: float) -> list[str]:
    progress, shift = database.get_marks().get(stat, (0.0, 0))
    progress = round(progress + change, 2)
    old_shift = shift
    needed = POINTS_TO_GET_MARK[stat]

    while abs(progress) >= needed:
        direction = 1 if progress > 0 else -1

        # As far as it goes: nothing more builds up that way.
        harmful = (direction > 0) == (stat in HARMFUL_WHEN_HIGH)
        limit = MARK_SHIFT_MAX_HARMFUL if harmful else MARK_SHIFT_MAX

        if shift * direction >= limit:
            progress = 0.0
            break

        shift += MARK_SHIFT * direction
        progress = round(progress - needed * direction, 2)

    database.set_mark(stat, progress, shift)

    if shift == old_shift:
        return []

    normal = STAT_DRIFT[stat][0]
    why = MARKS[stat]["up" if shift > old_shift else "down"]
    return [
        f"{EMOJI.MARK} **A lasting mark:** {why}. {stat.capitalize()} now settles "
        f"at {normal + shift} (was {normal + old_shift})."
    ]


def marks_text() -> str:
    """Where the marked stats settle now, for the character sheet (may be empty)."""

    return " • ".join(
        f"{stat.capitalize()} settles at {STAT_DRIFT[stat][0] + shift}"
        for stat, shift in mark_shifts().items()
    )
