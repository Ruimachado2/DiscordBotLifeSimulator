"""
Who is telling this life (data/storytellers.py): voted on the first day,
and it changes how often trouble turns up for the rest of the life.
"""

from .data.storytellers import STORYTELLER_CARD, STORYTELLERS
from .types import Character


def storyteller_of(character: Character) -> str | None:
    """The life's storyteller flag, or None."""

    have = character.get("flags", [])
    return next((flag for flag in STORYTELLERS if flag in have), None)


def trouble_factor(character: Character) -> float:
    """What this life's storyteller multiplies the chances of trouble by."""

    teller = storyteller_of(character)

    if teller is None:
        return 1.0

    data = STORYTELLERS[teller]
    factor: float = data["trouble"]

    for age, later in data.get("by_age", []):
        if character["age"] >= age:
            factor = later

    return factor


def needs_storyteller(character: Character) -> bool:
    """Is today the day this life's storyteller is chosen?"""

    return character["day"] == 1 and storyteller_of(character) is None


__all__ = ["STORYTELLER_CARD", "needs_storyteller", "storyteller_of", "trouble_factor"]
