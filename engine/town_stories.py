"""
What the town's longer stories share (data/town_stories.py): a hidden
answer for each life, options that are right or wrong because of it, and
booking a story's next card.

The answers come from the life's fate seed, so they're never saved and
never change half-way. An option with "answer" works if it matches its
story's (truth_level(), used by rolls.py): the dice only decide how well.
"""

import random

import database
from events import get_event

from .data.constants import MILD_FAILURE, MILD_SUCCESS
from .data.town_stories import ANSWERS, CON_SIGNS
from .places import is_home
from .stages import fits_form
from .types import Character, Option

TRUTH_DECIDES = "The truth decides this one, not the dice"


def story_draw(character: Character, what: str) -> random.Random:
    """The same dice every time for this life and this question."""

    return random.Random(f"{character.get('fate_seed', 0)}:{what}")


def hidden_answer(story: str, character: Character) -> str:
    """This life's answer to a story. Never show it before the story is over."""

    return story_draw(character, f"{story}:answer").choice(ANSWERS[story])


def truth_level(option: Option, character: Character, level: int) -> int:
    """
    The outcome level of an option with an "answer": always a success if
    it's right and always a failure if it isn't, however the dice fell.
    """

    if option["answer"] == hidden_answer(option["category"], character):
        return max(level, MILD_SUCCESS)

    return min(level, MILD_FAILURE)


def con_signs(character: Character) -> dict[str, str]:
    """What gives the charming stranger away, as {con_sign_1}... in card text."""

    draw = story_draw(character, "long_con:signs")
    signs = CON_SIGNS[hidden_answer("long_con", character)]
    return {f"con_sign_{number}": draw.choice(pair) for number, pair in enumerate(signs, 1)}


def book_story_card(card: str, character: Character, in_days: int) -> int | None:
    """
    Book a story's card once a life, and return its day. None if it's
    booked or over already, or has to wait: the character is away, or is
    something that can't take part.
    """

    event = get_event(card)

    if (
        event is None
        or not is_home(character)
        or not fits_form(event, character)
        or any(event_id == card for event_id, _ in database.get_scheduled())
        or database.has_happened(card)
    ):
        return None

    day = character["day"] + in_days
    database.schedule_event(card, day)
    return day
