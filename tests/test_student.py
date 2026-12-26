"""College cards are only for characters who got into university."""

import database
import engine
from engine.types import Character, Event


def card(event_id: str) -> Event:
    return next(event for event in engine.EVENTS if event["id"] == event_id)


def test_getting_in_makes_them_a_student(character: Character) -> None:
    character["age"] = 19
    enrol = card("university")["options"][0]

    assert "student" in engine.resolve_option(enrol, character, roll=20)["flag_changes"]
    assert "student" not in engine.resolve_option(enrol, character, roll=1)["flag_changes"]


def test_graduation_needs_a_student() -> None:
    assert "student" in card("college_graduation_goose")["conditions"]["flags"]
    assert "-student" in card("college_graduation_goose")["sets"]["flags"]


def test_the_decision_is_booked_at_eighteen(character: Character) -> None:
    database.set_character(age=17, year_day=engine.days_per_year(17) - 1)

    report = engine.play_day(card("cast_scientist_arrives"), 0, roll=12)

    assert report["character_after"]["age"] == 18
    assert engine.choose_event(report["character_after"])["id"] == "university"
