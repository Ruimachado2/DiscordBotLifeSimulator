"""
Injuries: lasting "inj_" traits left by failures that hurt. They make
some rolls harder and lower the most health the character can have,
until a physio (or a lucky card) heals them with "-inj_any".
"""

import random

from .data.constants import (
    FLASK_FLAG,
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


def is_injury_change(change: str) -> bool:
    """Does this flag change give or heal an injury ("inj_...", "-inj_...", "-inj_any")?"""

    return change.lstrip("-").startswith(INJURY_PREFIX)


def split_injury_changes(flag_changes: list[str]) -> tuple[list[str], list[str]]:
    """A card's flag changes as (injury changes, everything else)."""

    injury_changes = [change for change in flag_changes if is_injury_change(change)]
    other_changes = [change for change in flag_changes if not is_injury_change(change)]
    return injury_changes, other_changes


def resolve_injuries(
    injury_changes: list[str], character: Character, level: int, effects: Changes
) -> list[str]:
    """
    The injury changes a roll makes, ready to apply: "-inj_any" swapped
    for one injury the character has (or dropped, if they have none),
    and maybe a new injury added after a bad failure that hurt. The
    flask's owner can be healed but never gets a new one.
    """

    owned = injuries_of(character)
    result = [change for change in injury_changes if change != f"-{HEAL_ANY_INJURY_FLAG}"]

    if len(result) != len(injury_changes) and owned:
        result.append(f"-{random.choice(owned)}")

    if random.random() < injury_chance(level, effects):
        free = [flag for flag in INJURIES if flag not in owned and flag not in result]

        if free:
            result.append(random.choice(free))

    if FLASK_FLAG in character.get("flags", []):
        return [change for change in result if change.startswith("-")]

    return result
