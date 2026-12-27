"""
Life ambitions: a goal for the whole life, picked by the channel
(data/ambitions.py). Each night one more step may be ticked off; enough
of them bring the ambition's crossroads card, and all of them fulfil it.
"""

import database

from .data.ambitions import (
    AMBITION_CARD_WAIT_DAYS,
    AMBITION_CARDS,
    AMBITION_FULFILLED_REWARD,
    AMBITION_PREFIX,
    AMBITION_STEP_REWARD,
    AMBITIONS,
    FULFILLED_PREFIX,
    STEPS_TO_REACH_CROSSROADS,
)
from .data.emojis import EMOJI
from .options import meets_conditions
from .types import Character


def ambition_of(character: Character) -> str | None:
    """The id of the character's ambition, or None before they have one."""

    return next((key for key in AMBITIONS if f"{AMBITION_PREFIX}{key}" in character["flags"]), None)


def is_fulfilled(ambition: str, character: Character) -> bool:
    return f"{FULFILLED_PREFIX}{ambition}" in character["flags"]


def due_ambition_card(age_before: int, age_after: int) -> str | None:
    """The card that asks for an ambition, on (or past) one of its birthdays."""

    reached = [card for age, card in AMBITION_CARDS.items() if age_before < age <= age_after]
    return reached[-1] if reached else None


def book_ambition_card(character_before: Character, character_after: Character) -> str | None:
    """Book the question for a day after the birthday. Returns the card's id."""

    card = due_ambition_card(character_before["age"], character_after["age"])

    if card:
        database.schedule_event(card, character_after["day"] + AMBITION_CARD_WAIT_DAYS)

    return card


def update_ambition(character: Character) -> list[str]:
    """
    Tick off the next step of the ambition that has come true (one a
    night), reward it, and book the crossroads or fulfil the ambition.
    Returns what to tell the players.
    """

    key = ambition_of(character)

    if key is None or is_fulfilled(key, character):
        return []

    ambition = AMBITIONS[key]
    done = database.get_ambition_steps(key)

    for number, step in enumerate(ambition["steps"]):
        if number in done or not any(
            meets_conditions(conditions, character) for conditions in step["any_of"]
        ):
            continue

        database.add_ambition_step(key, number, character["day"])
        count, goal = len(done) + 1, len(ambition["steps"])
        news = [
            f"{ambition['emoji']} A step closer to **{ambition['name'].lower()}** "
            f"({count} of {goal}): {step['name'].lower()}"
        ]

        if count == goal:
            database.update_character(AMBITION_FULFILLED_REWARD)
            flags = database.get_character()["flags"]
            database.set_character(flags=[*flags, f"{FULFILLED_PREFIX}{key}"])
            news.append(
                f"{EMOJI.AMBITION_FULFILLED} **They did it: {ambition['name'].lower()}.** "
                "This is what the channel wanted for them, and it came true."
            )
            return news

        database.update_character(AMBITION_STEP_REWARD)

        if count == STEPS_TO_REACH_CROSSROADS:
            database.schedule_event(ambition["crossroads"], character["day"] + 1)

        return news

    return []


def ambition_text(character: Character) -> str | None:
    """The ambition and its steps, for the poll and the status (None without one)."""

    key = ambition_of(character)

    if key is None:
        return None

    ambition = AMBITIONS[key]

    if is_fulfilled(key, character):
        return f"{ambition['emoji']} {ambition['name']}: {EMOJI.AMBITION_FULFILLED} fulfilled!"

    done = database.get_ambition_steps(key)
    steps = " • ".join(
        f"{EMOJI.STEP_DONE if number in done else EMOJI.STEP_LEFT} {step['name']}"
        for number, step in enumerate(ambition["steps"])
    )
    return f"{ambition['emoji']} **{ambition['name']}** ({len(done)} of {len(ambition['steps'])})\n{steps}"


def ambition_ending(character: Character) -> str | None:
    """How the ambition turned out, for the end of the life."""

    key = ambition_of(character)

    if key is None:
        return None

    ambition = AMBITIONS[key]
    wanted = f"{ambition['emoji']} The channel wanted them to **{ambition['name'].lower()}**. "

    if is_fulfilled(key, character):
        return wanted + "They did."

    done = len(database.get_ambition_steps(key))
    goal = len(ambition["steps"])

    if done == 0:
        return wanted + "They never got started."

    return wanted + f"They got {done} of {goal} steps of the way."
