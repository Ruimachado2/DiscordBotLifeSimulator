"""Omens earned by what happened the day before (EARNED_OMENS in engine/data/omens.py)."""

from datetime import date

import pytest

import database
import engine
from engine.data import omens
from engine.types import Character

HAPPY_POEM = omens.EARNED_OMENS[0]["after"]

# A day with no omen of its own: special dates beat earned omens.
ORDINARY_DAY = date(2026, 3, 10)


@pytest.fixture(autouse=True)
def ordinary_day(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(engine.dates, "TODAY", ORDINARY_DAY)


def play_poem(roll: int) -> None:
    """Play the happy-poem option of the poetry card with a fixed roll."""

    card = engine.RAW_EVENTS[HAPPY_POEM["event"]]
    index = next(i for i, o in enumerate(card["options"]) if o["key"] == HAPPY_POEM["option"])
    engine.play_day(card, index, roll=roll, omen=None)


def test_a_natural_20_on_the_happy_poem_gives_the_next_poll_a_double_rainbow(
    character: Character,
) -> None:
    play_poem(20)

    omen = engine.omen_for(database.get_character())

    assert omen is not None
    assert omen["id"] == omens.EARNED_OMENS[0]["omen"]


def test_a_lesser_success_gives_no_earned_omen(character: Character) -> None:
    play_poem(15)

    omen = engine.omen_for(database.get_character())

    assert omen is None or omen["id"] != omens.EARNED_OMENS[0]["omen"]
