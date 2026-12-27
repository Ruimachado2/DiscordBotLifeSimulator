"""Echo cards bring up a real day of this life, once each."""

import database
import engine
from engine.data.echoes import DAYS_TO_ECHO
from engine.types import Character, Event

CARD: Event = next(e for e in engine.EVENTS if e.get("echo") == "disaster")


def live(day: int, outcome: str, fate: bool = False) -> None:
    database.save_history(
        day,
        "food_burnt_popcorn",
        f"Day {day}",
        "Own up",
        1,
        3,
        outcome,
        fate=fate,
        age=20,
        option_key="x",
    )


def test_only_days_that_fit_are_brought_up(character: Character) -> None:
    character["day"] = DAYS_TO_ECHO + 5
    assert engine.echoed_day(CARD, character) is None

    live(1, "High success")  # a triumph, not a disaster
    live(2, "High failure", fate=True)  # not the channel's doing
    live(character["day"] - 1, "High failure")  # too soon
    assert engine.echoed_day(CARD, character) is None

    live(5, "High failure")
    row = engine.echoed_day(CARD, character)
    assert row and row["day"] == 5


def test_the_text_and_the_cause_name_the_same_day(character: Character) -> None:
    character["day"] = 40
    live(3, "Extreme failure")
    live(4, "Extreme failure")
    shown = engine.personalise_event(CARD, character)
    cause = engine.event_cause(CARD, character)

    assert cause and cause["event_title"] in shown["description"]
    assert "{past_" not in str(shown)


def test_a_day_is_only_brought_up_once(character: Character) -> None:
    character["day"] = 40
    live(3, "High failure")
    database.add_link(20, CARD["id"], "x", 3, "Day 3", "Own up")
    assert engine.echoed_day(CARD, character) is None
