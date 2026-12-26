"""College cards are only for characters who got into university."""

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
