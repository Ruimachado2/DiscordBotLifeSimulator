"""
Taking items away: "-item_any" in a card's sets removes the least
valuable item the character owns (the ranking is in data/items.py).
A character with no items loses nothing.
"""

from .data.items import (
    ARTEFACT_PREFIX,
    ITEMS_LEAST_VALUABLE_FIRST,
    TAKE_ANY_ARTEFACT_FLAG,
    TAKE_ANY_ITEM_FLAG,
)
from .types import Character


def items_of(character: Character) -> list[str]:
    """The items the character owns, least valuable first."""

    flags = character.get("flags", [])

    return [item for item in ITEMS_LEAST_VALUABLE_FIRST if item in flags]


def artefacts_of(character: Character) -> list[str]:
    """The strange mood artefacts the character owns."""

    return [item for item in items_of(character) if item.startswith(ARTEFACT_PREFIX)]


def resolve_item_losses(flag_changes: list[str], character: Character) -> list[str]:
    """
    The flag changes a roll makes, with "-item_any" swapped for removing
    the least valuable item the character has (or dropped, if none).
    """

    take_any = f"-{TAKE_ANY_ITEM_FLAG}"
    result = [change for change in flag_changes if change != take_any]
    owned = items_of(character)
    taken = [item for item in owned if f"-{item}" not in result]

    for _ in range(len(flag_changes) - len(result)):
        if taken:
            result.append(f"-{taken.pop(0)}")

    give_artefact = f"-{TAKE_ANY_ARTEFACT_FLAG}"

    if give_artefact in result:
        result.remove(give_artefact)
        result += [f"-{item}" for item in artefacts_of(character)[:1]]

    return result
