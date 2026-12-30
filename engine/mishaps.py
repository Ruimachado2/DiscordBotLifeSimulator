"""
Freak mishaps: on any night, a tiny chance that something daft (a
falling piano, a grape, a swan) nearly ends the life. That close shave
is a warning: a card the next day, and others in events/close_shaves/,
can put it right. Until one does, the same thing may come back and
finish the job. Being run down (low health, high stress) makes both
likelier; being fit makes them rarer. The list is in engine/data/mishaps.py.
"""

import random

import database

from .data.constants import (
    CLOSE_SHAVE_CHANCE,
    FITNESS_TO_BE_FIT,
    FLASK_FLAG,
    HEALTH_TO_BE_RUN_DOWN,
    MISHAP_CHANCE,
    MISHAP_FIT_FACTOR,
    MISHAP_RUN_DOWN_FACTOR,
    STRESS_TO_BE_RUN_DOWN,
)
from .data.emojis import EMOJI
from .data.mishaps import CLOSE_SHAVE_CARD, CLOSE_SHAVE_FLAG, MISHAPS
from .data.places import HOME
from .effects import apply_flag_changes
from .names import name_values
from .storyteller import trouble_factor
from .types import Character


def mishap_chance(character: Character, chance: float) -> float:
    """A nightly chance, for this character: tougher when run down, none with the flask."""

    if FLASK_FLAG in character["flags"]:
        return 0

    if character["health"] <= HEALTH_TO_BE_RUN_DOWN or character["stress"] >= STRESS_TO_BE_RUN_DOWN:
        chance *= MISHAP_RUN_DOWN_FACTOR

    if character["fitness"] >= FITNESS_TO_BE_FIT:
        chance *= MISHAP_FIT_FACTOR

    return chance * trouble_factor(character)


def freak_mishap(character: Character) -> str | None:
    """
    The cause of death if the thing that nearly got the character comes
    back tonight, else None. Never before the card that lets them put it
    right has been played.
    """

    cause = database.get_close_shave()

    if (
        CLOSE_SHAVE_FLAG not in character["flags"]
        or cause is None
        or any(card == CLOSE_SHAVE_CARD for card, _ in database.get_scheduled())
        or random.random() >= mishap_chance(character, MISHAP_CHANCE)
    ):
        return None

    return cause


def close_shave(character: Character) -> str | None:
    """
    Maybe a near miss tonight: marks the character, books the card that
    can put it right and returns what to tell the players.
    """

    if (
        CLOSE_SHAVE_FLAG in character["flags"]
        or character["place"] != HOME
        or random.random() >= mishap_chance(character, CLOSE_SHAVE_CHANCE)
    ):
        return None

    cause = random.choice(list(MISHAPS))
    near_miss = MISHAPS[cause].format(who=name_values(character)["name"])
    database.set_character(flags=apply_flag_changes(character["flags"], [CLOSE_SHAVE_FLAG]))
    database.set_close_shave(cause, character["day"])
    database.schedule_event(CLOSE_SHAVE_CARD, character["day"] + 1)

    return (
        f"{EMOJI.CLOSE_SHAVE} **A close shave:** {near_miss}. "
        "It'll be back, unless something's done about it."
    )
