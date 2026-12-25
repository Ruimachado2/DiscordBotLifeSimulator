"""
Freak mishaps: on any night, a tiny chance that something daft and
sudden ends the life (a falling piano, a grape, a swan). Careful play
can't dodge it completely, so not every life reaches old age. Being
run down (low health, high stress) makes it likelier; being fit makes
it rarer. The list is in engine/data/mishaps.py.
"""

import random

from .data.constants import (
    FITNESS_TO_BE_FIT,
    FLASK_FLAG,
    HEALTH_TO_BE_RUN_DOWN,
    MISHAP_CHANCE,
    MISHAP_FIT_FACTOR,
    MISHAP_RUN_DOWN_FACTOR,
    STRESS_TO_BE_RUN_DOWN,
)
from .data.mishaps import MISHAPS
from .types import Character


def mishap_chance(character: Character) -> float:
    """Tonight's chance of a fatal freak mishap (none with the flask)."""

    if FLASK_FLAG in character["flags"]:
        return 0

    chance = MISHAP_CHANCE

    if character["health"] <= HEALTH_TO_BE_RUN_DOWN or character["stress"] >= STRESS_TO_BE_RUN_DOWN:
        chance *= MISHAP_RUN_DOWN_FACTOR

    if character["fitness"] >= FITNESS_TO_BE_FIT:
        chance *= MISHAP_FIT_FACTOR

    return chance


def freak_mishap(character: Character) -> str | None:
    """The cause of death if a freak mishap strikes tonight, else None."""

    if random.random() >= mishap_chance(character):
        return None

    return random.choice(MISHAPS)
