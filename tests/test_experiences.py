"""
Life experiences: a record of things that happened (learning to drive)
that cards read to offer or lock options, and nothing else.
"""

import copy

import engine
from engine.types import Character, Event, Option


def card(event_id: str) -> Event:
    return copy.deepcopy(engine.RAW_EVENTS[event_id])


def option(event: Event, label: str) -> Option:
    return next(o for o in event["options"] if o["label"] == label)


def labels(event: Event, character: Character) -> list[str]:
    return [o["label"] for o in engine.real_options(event, character)]


def test_passing_a_lesson_teaches_driving(character: Character) -> None:
    lessons = option(card("behind_the_wheel"), "Teach yourself in a car park")

    passed = engine.resolve_option(lessons, character, roll=20)
    failed = engine.resolve_option(lessons, character, roll=1)

    assert passed["experience_changes"] == ["driving"]
    assert failed["experience_changes"] == []
    assert "experiences" not in passed["sets"]


def test_driving_unlocks_options_and_ends_the_lessons(character: Character) -> None:
    caravan = card("rel_caravan_gale")
    lessons = card("behind_the_wheel")
    character["partner"] = "dating"

    assert "Drive to a hotel" not in labels(caravan, character)
    assert engine.meets_conditions(lessons.get("conditions"), character)

    assert engine.apply_experience_changes(["driving"], character["day"]) == ["driving"]

    assert "Drive to a hotel" in labels(caravan, character)
    assert not engine.meets_conditions(lessons.get("conditions"), character)


def test_experiences_are_recorded_once_and_can_be_lost(character: Character) -> None:
    engine.apply_experience_changes(["driving"], 3)

    assert engine.apply_experience_changes(["driving"], 9) == []
    assert engine.experiences_of() == {"driving": 3}
    assert engine.apply_experience_changes(["-driving"], 10) == ["-driving"]
    assert engine.experiences_of() == {}


def test_experiences_never_change_the_roll(character: Character) -> None:
    hotel = option(card("rel_caravan_gale"), "Drive to a hotel")
    before = engine.resolve_option(hotel, character, roll=10)

    engine.apply_experience_changes(["driving"], character["day"])
    after = engine.resolve_option(hotel, character, roll=10)

    assert after["modifier"] == before["modifier"]
    assert after["level"] == before["level"]


def test_a_new_life_starts_with_none(character: Character) -> None:
    engine.apply_experience_changes(["driving"], character["day"])

    engine.new_life(inherit=False)

    assert engine.experiences_of() == {}


def test_the_card_checker_refuses_unknown_experiences() -> None:
    event = card("behind_the_wheel")
    event["conditions"] = {"experiences": ["-flying"]}
    event["options"][0]["sets"] = {"experiences": ["swimmming"]}

    problems = engine.card_problems(event)

    assert any("unknown experience '-flying'" in p for p in problems)
    assert any("unknown experience 'swimmming'" in p for p in problems)
