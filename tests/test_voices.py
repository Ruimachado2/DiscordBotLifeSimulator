import engine
from engine.data.voices import VOICES
from engine.types import Character, Event


def event(**extra: object) -> Event:
    options = [{"label": "Walk", "effects": {}, "checks": {}, **extra}]
    return {"id": "voice_test", "options": options}  # type: ignore[typeddict-item]


def speak(card: Event, character: Character) -> list[tuple[str, str]]:
    heard = []

    for day in range(1, 80):
        character["day"] = day
        line = engine.voice_line(card, character)

        if line:
            heard.append(line)

    return heard


def test_a_stressed_character_hears_stress(character: Character) -> None:
    character["stress"] = VOICES["stress"]["when"]["stress"]["min"]

    assert any("Walk" in text for _, text in speak(event(), character))


def test_voices_never_point_at_a_town_answer(character: Character) -> None:
    character["stress"] = character["intelligence"] = 90

    assert not any("Walk" in text for _, text in speak(event(answer="x"), character))
