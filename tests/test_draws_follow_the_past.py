"""Events that follow from an earlier choice are likelier, and guaranteed after a quiet spell."""

import database
import engine
from engine.data.consequences import QUIET_DAYS_TO_GUARANTEE_CONSEQUENCE
from engine.types import Character, Event


def test_following_from_a_choice_makes_an_event_likelier(character: Character) -> None:
    event = next(
        e
        for e in engine.EVENTS
        if any(not f.startswith("-") for f in e.get("conditions", {}).get("flags", []))
        and e["conditions"]["flags"][0] not in ("has_job", "student")
    )
    flag = next(f for f in event["conditions"]["flags"] if not f.startswith("-"))
    before = engine.event_weight(event, character, engine.draw_state(character))
    database.set_cause(f"flag:{flag}", 1, "x", "The Start", "Go", "channel")
    after = engine.event_weight(event, character, engine.draw_state(character))

    assert after > before


def draw(character: Character) -> tuple[list[Event], str]:
    return engine.eligible_events(character, set(), set())


def test_a_quiet_spell_brings_the_past_back(character: Character) -> None:
    character.update(day=QUIET_DAYS_TO_GUARANTEE_CONSEQUENCE + 1, flags=["item_gym"])
    assert draw(character)[1] == "normal"  # nothing to come back

    database.set_cause("flag:item_gym", 1, "x", "The shop", "Join the gym", "channel")
    events, rule = draw(character)

    assert rule == "the past"
    assert all("item_gym" in e["conditions"]["flags"] for e in events)

    database.add_link(character["day"] - 1, "y", "Spot Me", 1, "The shop", "Join the gym")
    assert draw(character)[1] == "normal"
