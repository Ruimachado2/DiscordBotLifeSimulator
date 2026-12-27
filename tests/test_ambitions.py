"""Life ambitions: picking one, ticking off its steps, the crossroads and fulfilling it."""

import pytest

import database
import engine
from engine.types import Character


def pick(card: str, dream: str, roll: int) -> None:
    event = engine.get_event(card)
    assert event is not None
    index = next(i for i, option in enumerate(event["options"]) if option["key"] == dream)
    engine.play_day(event, index, roll=roll, omen=None)


@pytest.mark.parametrize("roll", [1, 20])
def test_a_dream_is_picked_whatever_the_roll(character: Character, roll: int) -> None:
    database.set_character(age=18)
    pick("ambition_young", "town", roll)

    assert engine.ambition_of(database.get_character()) == "town"


def test_a_new_dream_replaces_the_old_one(character: Character) -> None:
    database.set_character(age=40, flags=["ambition_town"])
    pick("ambition_midlife", "weird", 10)
    flags = database.get_character()["flags"]

    assert [flag for flag in flags if flag.startswith("ambition_")] == ["ambition_weird"]


def test_the_question_comes_on_its_birthdays_even_when_years_are_skipped() -> None:
    assert engine.due_ambition_card(17, 18) == "ambition_young"
    assert engine.due_ambition_card(16, 30) == "ambition_young"
    assert engine.due_ambition_card(39, 40) == "ambition_midlife"
    assert engine.due_ambition_card(20, 21) is None


def test_steps_are_ticked_one_a_night_then_the_crossroads_and_the_end(
    character: Character,
) -> None:
    steps = engine.AMBITIONS["family"]["steps"]
    database.set_character(
        flags=["ambition_family"], partner="married", living="own_place", children=1
    )

    for night in range(1, len(steps) + 1):
        assert engine.update_ambition(database.get_character())
        assert len(database.get_ambition_steps("family")) == night

    now = database.get_character()
    booked = [event_id for event_id, _ in database.get_scheduled()]

    assert booked.count(engine.AMBITIONS["family"]["crossroads"]) == 1
    assert engine.is_fulfilled("family", now)
    assert engine.update_ambition(now) == []
    assert "They did" in (engine.ambition_ending(now) or "")


def test_no_ambition_means_no_steps(character: Character) -> None:
    assert engine.update_ambition(character) == []
    assert engine.ambition_text(character) is None


def test_every_ambition_has_its_trait_and_cards() -> None:
    for key, ambition in engine.AMBITIONS.items():
        assert f"ambition_{key}" in engine.TRAITS
        assert engine.get_event(ambition["crossroads"]) is not None


def test_what_a_choice_says_counts_even_when_the_roll_fails(character: Character) -> None:
    option = engine.EVENTS[0]["options"][0].copy()
    option["choice_sets"] = {"rep": {"council": "+3"}}

    for roll in (1, 5, 20):
        result = engine.resolve_option(option, character, roll=roll)
        assert result["rep_changes"]["council"] == "+3"
