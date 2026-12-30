import engine
from engine.types import Character, Event


def event(*options: dict) -> Event:
    return {"id": "door_test", "options": [{"effects": {}, **o} for o in options]}  # type: ignore[typeddict-item]


def test_stat_door_is_shown_with_what_it_needs(character: Character) -> None:
    option = {"label": "Climb", "conditions": {"fitness": {"min": character["fitness"] + 1}}}
    door = engine.shut_door(event(option), character)

    assert door is not None
    assert "Fitness" in engine.shut_door_text(door[1])


def test_open_options_are_not_doors(character: Character) -> None:
    assert engine.shut_door(event({"label": "Walk"}), character) is None


def test_secret_flags_and_answers_stay_hidden(character: Character) -> None:
    secret = {"label": "Secret", "conditions": {"flags": ["witch_powers"]}}
    answer = {"label": "Guess", "answer": "x", "conditions": {"money": {"min": 10**6}}}

    assert engine.shut_door(event(secret, answer), character) is None
