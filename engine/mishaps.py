"""
Freak mishaps: on any night, a tiny chance that something daft and
sudden ends the life (a falling piano, a grape, a swan). Careful play
can't dodge it completely, so not every life reaches old age. Being
run down (low health, high stress) makes it likelier; being fit makes
it rarer. The list is in engine/data/mishaps.py.
"""

import random

from .data.constants import (
    FIT_FROM,
    MISHAP_CHANCE,
    MISHAP_FIT_FACTOR,
    MISHAP_RUN_DOWN_FACTOR,
    MISHAP_RUN_DOWN_HEALTH,
    MISHAP_RUN_DOWN_STRESS,
)
from .data.mishaps import MISHAPS
from .types import Character


def mishap_chance(character: Character) -> float:
    """Tonight's chance of a fatal freak mishap."""

    chance = MISHAP_CHANCE

    if (
        character["health"] <= MISHAP_RUN_DOWN_HEALTH
        or character["stress"] >= MISHAP_RUN_DOWN_STRESS
    ):
        chance *= MISHAP_RUN_DOWN_FACTOR

    if character["fitness"] >= FIT_FROM:
        chance *= MISHAP_FIT_FACTOR

    return chance


def freak_mishap(character: Character) -> str | None:
    """The cause of death if a freak mishap strikes tonight, else None."""

    if random.random() >= mishap_chance(character):
        return None

    return random.choice(MISHAPS)
