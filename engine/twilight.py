"""
The last act of a life: health scares in old age, and how frail or hale
the character is changing their chance of dying of old age. The
twilight cards themselves are in events/twilight/.
"""

import random

from .data.constants import (
    BUCKET_LIST_GOAL,
    FIT_FROM,
    FIT_SCARE_FACTOR,
    FRAIL_DEATH_FACTOR,
    FRAIL_FROM,
    FRAIL_HEALTH,
    HALE_DEATH_FACTOR,
    HALE_HEALTH,
    SCARE_CHANCE,
    SCARE_CHANCE_MAX,
    SCARE_CHANCE_PER_YEAR,
)
from .data.twilight import HEALTH_SCARES
from .stages import form_of
from .types import Character, Upkeep


def health_scare_chance(character: Character) -> float:
    """Tonight's chance of a health scare (0 before FRAIL_FROM or if ageless)."""

    if character["age"] < FRAIL_FROM or form_of(character).get("ageless"):
        return 0

    chance = min(
        SCARE_CHANCE_MAX, SCARE_CHANCE + SCARE_CHANCE_PER_YEAR * (character["age"] - FRAIL_FROM)
    )

    if character["fitness"] >= FIT_FROM:
        chance *= FIT_SCARE_FACTOR

    return chance


def twilight_upkeep(character: Character) -> list[Upkeep]:
    """A health scare overnight, sometimes, for the old."""

    if random.random() >= health_scare_chance(character):
        return []

    reason, changes = random.choice(HEALTH_SCARES)
    return [(reason, dict(changes))]


def old_age_factor(character: Character) -> float:
    """
    How much likelier (or less likely) dying of old age is: frail
    characters go sooner, fit and healthy ones hang on.
    """

    if character["health"] <= FRAIL_HEALTH:
        return FRAIL_DEATH_FACTOR

    if character["fitness"] >= FIT_FROM and character["health"] >= HALE_HEALTH:
        return HALE_DEATH_FACTOR

    return 1.0


def bucket_list(character: Character) -> int:
    """How many bucket-list dreams the character has ticked off."""

    return sum(flag.startswith("bucket_") for flag in character["flags"])


def bucket_list_done(character: Character) -> bool:
    return bucket_list(character) >= BUCKET_LIST_GOAL
