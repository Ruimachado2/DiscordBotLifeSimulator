"""
Injuries: lasting "inj_" traits left by failures that hurt. They make
some rolls harder and lower the most health the character can have,
until a physio (or a lucky card) heals them with "-inj_any".
"""

import random

from .data.constants import (
    HEAL_ANY_INJURY_FLAG,
    HEALTH_LOSS_TO_RISK_INJURY,
    INJURY_CHANCES,
    INJURY_PREFIX,
)
from .data.traits import TRAITS
from .types import Changes, Character

INJURIES = [flag for flag in TRAITS if flag.startswith(INJURY_PREFIX)]


def injuries_of(character: Character) -> list[str]:
    """The character's injuries, oldest name first."""

    return [flag for flag in character.get("flags", []) if flag in INJURIES]


def injury_chance(level: int, effects: Changes) -> float:
    """The chance a roll leaves an injury: a bad failure that hurt."""

    if effects.get("health", 0) > -HEALTH_LOSS_TO_RISK_INJURY:
        return 0

    return INJURY_CHANCES.get(level, 0)


def resolve_injuries(
    changes: list[str], character: Character, level: int, effects: Changes
) -> list[str]:
    """
    Flag changes with "-inj_any" swapped for one injury the character
    has (or dropped, if they have none), and maybe a new injury added
    after a bad failure that hurt.
    """

    owned = injuries_of(character)
    result = [change for change in changes if change != f"-{HEAL_ANY_INJURY_FLAG}"]

    if len(result) != len(changes) and owned:
        result.append(f"-{random.choice(owned)}")

    if random.random() < injury_chance(level, effects):
        free = [flag for flag in INJURIES if flag not in owned and flag not in result]

        if free:
            result.append(random.choice(free))

    return result
