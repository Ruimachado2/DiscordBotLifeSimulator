"""
Injury changes a card makes: "-inj_any" heals one injury the character
has, and only injury changes go through the injury rules.
"""

import engine
from engine.types import Character

HEAL_ANY = f"-{engine.HEAL_ANY_INJURY_FLAG}"
NO_HARM: dict[str, int] = {}


def an_injury() -> str:
    return engine.INJURIES[0]


def test_a_card_flag_list_splits_into_injury_changes_and_the_rest() -> None:
    sprain = an_injury()
    changes = ["famous", HEAL_ANY, sprain, f"-{sprain}", "-has_cat"]

    injury_changes, other_changes = engine.split_injury_changes(changes)

    assert injury_changes == [HEAL_ANY, sprain, f"-{sprain}"]
    assert other_changes == ["famous", "-has_cat"]


def test_healing_any_injury_heals_one_they_have(character: Character) -> None:
    sprain = an_injury()
    character["flags"] = [sprain]

    resolved = engine.resolve_injuries([HEAL_ANY], character, engine.MILD_SUCCESS, NO_HARM)

    assert resolved == [f"-{sprain}"]


def test_healing_any_injury_does_nothing_without_one(character: Character) -> None:
    character["flags"] = []

    assert engine.resolve_injuries([HEAL_ANY], character, engine.MILD_SUCCESS, NO_HARM) == []
