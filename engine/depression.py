"""
Depression: low, stressful days build up gloom, and enough gloom makes
the character depressed until better days wear it away again.

While depressed (the "depressed" flag, a trait in data/traits.py):
every roll is harder (except in the depression's own events, the way
out), everyday happiness settles lower, the character withdraws from
people, and the cards in events/depression/ turn up. Cards help with
{"gloom": "-3"} in sets. The numbers are in data/constants.py.

The creepy man in the bunny suit (a cast member, data/cast.py) taunts a
depressed character while he's in their life: good days lift less
gloom, and the way-out events are harder.
"""

from typing import Literal

import database

from .data.cast import BUNNY, BUNNY_RELIEF_CUT, BUNNY_TAUNT_PENALTY, CAST, MET
from .data.constants import (
    DEPRESSED_HAPPINESS_NORMAL_SHIFT,
    DEPRESSED_PER_DAY,
    DEPRESSED_ROLL_PENALTY,
    GLOOM_LIFTED_ON_GOOD_DAY,
    GLOOM_MAX,
    GLOOM_TO_BE_DEPRESSED,
    HAPPINESS_FOR_GOOD_DAY,
    HAPPINESS_TO_ADD_GLOOM,
    STAR_FLAG,
    STRESS_TO_ADD_MORE_GLOOM,
)
from .data.emojis import EMOJI
from .effects import apply_flag_changes
from .types import Character, Modifier, Option, Upkeep

DEPRESSED = "depressed"

# Kept after the depression lifts, for stories and the achievement.
WAS_DEPRESSED = "was_depressed"

# What a day did to the depression.
DepressionChange = Literal["started", "lifted"]


def is_depressed(character: Character) -> bool:
    return DEPRESSED in character["flags"]


def taunter() -> str | None:
    """The bunny-suit man's name if he's in the character's life (met, not gone)."""

    person = database.get_cast().get(BUNNY)
    return person["name"] if person and person["met"] == MET else None


def gloom_points(character: Character) -> int:
    """How much gloom a day like this adds: 0, 1 (unhappy) or 2 (unhappy and stressed)."""

    if character["happiness"] > HAPPINESS_TO_ADD_GLOOM:
        return 0

    return 1 + (character["stress"] >= STRESS_TO_ADD_MORE_GLOOM)


def is_good_day(character: Character) -> bool:
    """A day good enough to help a depression lift."""

    return (
        character["happiness"] >= HAPPINESS_FOR_GOOD_DAY
        and character["stress"] < STRESS_TO_ADD_MORE_GLOOM
    )


def next_gloom(character: Character) -> int:
    """The gloom after today, from how the day ended."""

    gloom = character["gloom"]
    points = gloom_points(character)

    if points:
        # Under their own star gloom builds half as fast: a one-point day
        # only counts every other day, a two-point day counts as one.
        if STAR_FLAG in character["flags"]:
            points = (points + character["day"] % 2) // 2

        gloom += points
    elif is_depressed(character) and is_good_day(character):
        gloom -= GLOOM_LIFTED_ON_GOOD_DAY - (BUNNY_RELIEF_CUT if taunter() else 0)
    else:
        gloom -= 1

    return max(0, min(GLOOM_MAX, gloom))


def update_depression(character_before: Character) -> DepressionChange | None:
    """
    At the end of the day: count today's gloom, and start or lift the
    depression. before is the character when the day began, to notice a
    card that lifted it ("-depressed") or caused it ("depressed").
    Returns what changed, if anything.
    """

    character = database.get_character()
    was, now = is_depressed(character_before), is_depressed(character)

    # A card did it directly.
    if was and not now:
        database.set_character(gloom=0)
        return "lifted"

    if now and not was:
        database.set_character(
            gloom=max(character["gloom"], GLOOM_TO_BE_DEPRESSED),
            flags=apply_flag_changes(character["flags"], [WAS_DEPRESSED]),
        )
        return "started"

    gloom = next_gloom(character)
    database.set_character(gloom=gloom)

    if not now and gloom >= GLOOM_TO_BE_DEPRESSED:
        database.set_character(
            flags=apply_flag_changes(character["flags"], [DEPRESSED, WAS_DEPRESSED])
        )
        return "started"

    if now and gloom == 0:
        database.set_character(flags=apply_flag_changes(character["flags"], [f"-{DEPRESSED}"]))
        return "lifted"

    return None


def depression_modifiers(option: Option, character: Character) -> list[Modifier]:
    """
    [(reason, amount)] for rolls while depressed. The depression's own
    events (getting help, reaching out) are spared: they're the way out.
    """

    if not is_depressed(character):
        return []

    if option.get("category") != "depression":
        return [("Depressed", -DEPRESSED_ROLL_PENALTY)]

    # The way out is spared the depression's own penalty, but not his taunts.
    name = taunter()
    return [(f"{CAST[BUNNY]['emoji']} {name} sniggers", -BUNNY_TAUNT_PENALTY)] if name else []


def depression_upkeep(character: Character) -> list[Upkeep]:
    """The daily toll of depression: pulling away from people."""

    return [("Depression", dict(DEPRESSED_PER_DAY))] if is_depressed(character) else []


def depression_normals(character: Character) -> dict[str, int]:
    """How far depression moves the everyday normals, {stat: shift}."""

    return {"happiness": DEPRESSED_HAPPINESS_NORMAL_SHIFT} if is_depressed(character) else {}


def depression_text(character: Character) -> str:
    """The status line: depressed, or gloom building up (empty if neither)."""

    if is_depressed(character):
        name = taunter()
        taunts = (
            f"\n{CAST[BUNNY]['emoji']} {name} keeps taunting you: good days help less"
            if name
            else ""
        )
        return (
            f"{EMOJI.DEPRESSED} Depressed: -{DEPRESSED_ROLL_PENALTY} to every roll "
            f"(gloom {character['gloom']}; good days help it lift){taunts}"
        )

    if character["gloom"] >= GLOOM_TO_BE_DEPRESSED // 2:
        return f"{EMOJI.GLOOM} Feeling the gloom: {character['gloom']}/{GLOOM_TO_BE_DEPRESSED} towards depression"

    return ""


def depression_change_text(change: DepressionChange | None) -> str:
    """What today did to the depression, in words (empty if nothing)."""

    if change == "started":
        return (
            f"{EMOJI.DEPRESSED} The low days have caught up: depression sets in. "
            f"-{DEPRESSED_ROLL_PENALTY} to every roll, happiness settles lower, "
            "and friendships slip, until enough good days lift it."
        )

    if change == "lifted":
        return f"{EMOJI.DEPRESSION_LIFTS} The fog lifts. The depression is over, and colours look brighter again."

    return ""
