"""
Depression: low, stressful days build up gloom, and enough gloom makes
the character depressed until better days wear it away again.

While depressed (the "depressed" flag, a trait in data/traits.py):
every roll is harder (except in the depression's own events, the way
out), everyday happiness settles lower, the character withdraws from
people, and the cards in events/depression/ turn up. Cards help with
{"gloom": "-3"} in sets. The numbers are in data/constants.py.
"""

from typing import Literal

import database

from .data.constants import (
    DEPRESSED_DAILY,
    DEPRESSED_HAPPINESS_NORMAL,
    DEPRESSED_ROLL_PENALTY,
    DEPRESSION_AT,
    GLOOM_MAX,
    GLOOMY_HAPPINESS,
    GLOOMY_STRESS,
    GOOD_DAY_RELIEF,
    RECOVERY_HAPPINESS,
)
from .effects import apply_flag_changes
from .types import Character, Modifier, Option, Upkeep

DEPRESSED = "depressed"

# Kept after the depression lifts, for stories and the achievement.
WAS_DEPRESSED = "was_depressed"

# What a day did to the depression.
DepressionChange = Literal["started", "lifted"]


def is_depressed(character: Character) -> bool:
    return DEPRESSED in character["flags"]


def gloom_points(character: Character) -> int:
    """How much gloom a day like this adds: 0, 1 (unhappy) or 2 (unhappy and stressed)."""

    if character["happiness"] > GLOOMY_HAPPINESS:
        return 0

    return 1 + (character["stress"] >= GLOOMY_STRESS)


def is_good_day(character: Character) -> bool:
    """A day good enough to help a depression lift."""

    return character["happiness"] >= RECOVERY_HAPPINESS and character["stress"] < GLOOMY_STRESS


def next_gloom(character: Character) -> int:
    """The gloom after today, from how the day ended."""

    gloom = character["gloom"]
    points = gloom_points(character)

    if points:
        gloom += points
    elif is_depressed(character) and is_good_day(character):
        gloom -= GOOD_DAY_RELIEF
    else:
        gloom -= 1

    return max(0, min(GLOOM_MAX, gloom))


def update_depression(before: Character) -> DepressionChange | None:
    """
    At the end of the day: count today's gloom, and start or lift the
    depression. before is the character when the day began, to notice a
    card that lifted it ("-depressed") or caused it ("depressed").
    Returns what changed, if anything.
    """

    character = database.get_character()
    was, now = is_depressed(before), is_depressed(character)

    # A card did it directly.
    if was and not now:
        database.set_character(gloom=0)
        return "lifted"

    if now and not was:
        database.set_character(
            gloom=max(character["gloom"], DEPRESSION_AT),
            flags=apply_flag_changes(character["flags"], [WAS_DEPRESSED]),
        )
        return "started"

    gloom = next_gloom(character)
    database.set_character(gloom=gloom)

    if not now and gloom >= DEPRESSION_AT:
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

    if not is_depressed(character) or option.get("category") == "depression":
        return []

    return [("Depressed", -DEPRESSED_ROLL_PENALTY)]


def depression_upkeep(character: Character) -> list[Upkeep]:
    """The daily toll of depression: pulling away from people."""

    return [("Depression", dict(DEPRESSED_DAILY))] if is_depressed(character) else []


def depression_normals(character: Character) -> dict[str, int]:
    """How far depression moves the everyday normals, {stat: shift}."""

    return {"happiness": DEPRESSED_HAPPINESS_NORMAL} if is_depressed(character) else {}


def depression_text(character: Character) -> str:
    """The status line: depressed, or gloom building up (empty if neither)."""

    if is_depressed(character):
        return (
            f"🌫️ Depressed: -{DEPRESSED_ROLL_PENALTY} to every roll "
            f"(gloom {character['gloom']}; good days help it lift)"
        )

    if character["gloom"] >= DEPRESSION_AT // 2:
        return f"🌧️ Feeling the gloom: {character['gloom']}/{DEPRESSION_AT} towards depression"

    return ""


def depression_change_text(change: DepressionChange | None) -> str:
    """What today did to the depression, in words (empty if nothing)."""

    if change == "started":
        return (
            "🌫️ The low days have caught up: depression sets in. "
            f"-{DEPRESSED_ROLL_PENALTY} to every roll, happiness settles lower, "
            "and friendships slip, until enough good days lift it."
        )

    if change == "lifted":
        return "🌤️ The fog lifts. The depression is over, and colours look brighter again."

    return ""
