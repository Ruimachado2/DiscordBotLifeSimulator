import database
import engine
from engine.data.thoughts import THOUGHT_DAYS
from engine.types import Character, DayReport


def test_a_thought_becomes_a_quirk_when_its_days_are_up(character: Character) -> None:
    database.set_character(flags=["think_what_if"], day=10)
    report: DayReport = {  # type: ignore[typeddict-item]
        "character_before": character,
        "event": {},
        "result": None,
        "depression": None,
        "scheduled": [],
    }

    engine.update_thoughts(report, database.get_character())
    database.set_character(day=10 + THOUGHT_DAYS)
    news = engine.update_thoughts(report, database.get_character())

    assert news
    assert "quirk_what_if" in database.get_character()["flags"]
    assert "think_what_if" not in database.get_character()["flags"]
