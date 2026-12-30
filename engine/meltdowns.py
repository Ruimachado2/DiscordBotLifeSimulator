"""
Stress meltdowns, like a Dwarf Fortress tantrum spiral: once stress
is high, the character may snap. A meltdown replaces the day's event
with a card marked "meltdown": True (events/meltdowns/). Every recent
meltdown makes the next one likelier, and meltdowns tend to make
things worse, so one can lead to another.
"""

import random

import database
from events import EVENTS, get_event

from .data.constants import (
    MELTDOWN_BASE_CHANCE,
    MELTDOWN_CHANCE_PER_STRESS,
    MELTDOWN_MAX_CHANCE,
    SPIRAL_CHANCE_PER_MELTDOWN,
    SPIRAL_WINDOW_DAYS,
    STRESS_TO_RISK_MELTDOWN,
)
from .data.emojis import EMOJI
from .options import meets_conditions, real_options
from .stages import fits_age, fits_form
from .storyteller import trouble_factor
from .types import Character, Event


def is_meltdown(event_id: str | None) -> bool:
    """Was this event (by id, from the history) a meltdown?"""

    event = get_event(event_id or "")
    return bool(event and event.get("meltdown"))


def recent_meltdowns(character: Character) -> int:
    """How many meltdowns the character had in the last SPIRAL_WINDOW_DAYS."""

    return sum(
        1
        for row in database.get_history()
        if row["day"] > character["day"] - SPIRAL_WINDOW_DAYS and is_meltdown(row["event_id"])
    )


def meltdown_chance(character: Character) -> float:
    """
    The chance (0 to 1) that today's event is a meltdown: none below
    STRESS_TO_RISK_MELTDOWN stress, then more for every point of stress and every
    recent meltdown (the spiral).
    """

    if character["stress"] < STRESS_TO_RISK_MELTDOWN:
        return 0.0

    chance = (
        MELTDOWN_BASE_CHANCE
        + (character["stress"] - STRESS_TO_RISK_MELTDOWN) * MELTDOWN_CHANCE_PER_STRESS
        + recent_meltdowns(character) * SPIRAL_CHANCE_PER_MELTDOWN
    )

    return min(MELTDOWN_MAX_CHANCE, chance * trouble_factor(character))


def meltdown_event(character: Character) -> Event | None:
    """Roll for a meltdown today. Returns the meltdown card, or None."""

    chance = meltdown_chance(character)

    if not chance or random.random() >= chance:
        return None

    cards = [
        event
        for event in EVENTS
        if event.get("meltdown")
        and fits_age(event, character["age"])
        and fits_form(event, character)
        and meets_conditions(event.get("conditions"), character)
        and len(real_options(event, character)) >= 2
    ]

    if not cards:
        return None

    return random.choices(cards, weights=[event.get("weight", 1) for event in cards])[0]


def meltdown_risk_text(character: Character) -> str | None:
    """The meltdown risk in a line, for the poll and the status (None if there's none)."""

    chance = meltdown_chance(character)

    if not chance:
        return None

    spiral = recent_meltdowns(character)
    text = f"{EMOJI.MELTDOWN} Meltdown risk: {round(chance * 100)}%"

    if spiral:
        text += f" (spiralling: {spiral} recent meltdown{'s' if spiral > 1 else ''})"

    return text
