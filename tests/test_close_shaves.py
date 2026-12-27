"""Freak mishaps: always a warning first, and a chance to put it right."""

import pytest

import database
import engine
from engine.data.mishaps import CLOSE_SHAVE_CARD, CLOSE_SHAVE_FLAG
from engine.types import Character


@pytest.fixture(autouse=True)
def every_night_is_unlucky(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("engine.mishaps.random.random", lambda: 0.0)


def test_the_first_strike_is_only_a_warning(character: Character) -> None:
    assert engine.freak_mishap(character) is None

    news = engine.close_shave(character)
    character = database.get_character()

    assert news and CLOSE_SHAVE_FLAG in character["flags"]
    assert database.get_scheduled() == [(CLOSE_SHAVE_CARD, character["day"] + 1)]


def test_nobody_dies_before_their_chance_and_then_of_what_nearly_got_them(
    character: Character,
) -> None:
    engine.close_shave(character)
    character = database.get_character()
    assert engine.freak_mishap(character) is None  # the card is still to come

    database.unschedule(CLOSE_SHAVE_CARD, character["day"] + 1)
    assert engine.freak_mishap(character) == database.get_close_shave()

    character["flags"].remove(CLOSE_SHAVE_FLAG)
    assert engine.freak_mishap(character) is None


def test_every_way_out_works_on_a_success() -> None:
    card = engine.get_event(CLOSE_SHAVE_CARD)
    assert card is not None
    ways_out = [
        o for o in card["options"] if f"-{CLOSE_SHAVE_FLAG}" in o.get("sets", {}).get("flags", [])
    ]
    assert len(ways_out) >= 2


def test_the_same_choice_again_is_easier(character: Character) -> None:
    option = engine.EVENTS[0]["options"][0]
    event_id, key = option["event_id"], option["key"]
    assert engine.modifiers.practice_modifiers(option) == []

    database.save_history(1, event_id, "x", "y", 1, 5, "High failure", option_key=key)
    ((_, learnt),) = engine.modifiers.practice_modifiers(option)
    database.save_history(2, event_id, "x", "y", 1, 18, "High success", option_key=key)
    ((_, practised),) = engine.modifiers.practice_modifiers(option)

    assert learnt > practised > 0
