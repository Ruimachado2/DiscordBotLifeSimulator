"""
Small helpers used all over the engine.
"""

from typing import Any, cast

from .types import Changes, Character


def format_modifier(amount: float) -> str:
    return f"+{amount}" if amount >= 0 else str(amount)


def is_good(stat: str, amount: float) -> bool:
    """Is this change good for the character? (Less stress is good.)"""

    return amount < 0 if stat == "stress" else amount > 0


def scale(effects: Changes, multiplier: float) -> Changes:
    return {
        stat: int(amount * multiplier)
        for stat, amount in effects.items()
        if int(amount * multiplier) != 0
    }


def merge(*changes: Changes) -> Changes:
    total: Changes = {}

    for change in changes:
        for stat, amount in change.items():
            total[stat] = total.get(stat, 0) + amount

    return {stat: amount for stat, amount in total.items() if amount}


def stat_value(character: Character, stat: str) -> int:
    """
    A stat (or other number) of the character, named by a variable:
    character[stat] works too, but mypy can only check a written key.
    """

    return cast(dict[str, Any], character)[stat]
