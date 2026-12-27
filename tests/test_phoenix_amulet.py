"""
The Phoenix Amulet: it undoes one death, and the owner comes back
changed. A comeback only happens if it can really change them.
"""

import random

import database
import engine
from engine.types import Character

COMES_BACK_TO_TRY = 30


def die_with_amulet(form: str = "human") -> Character:
    """Save the character as dead, in this form, owning only the amulet."""

    database.set_character(
        alive=0, cause_of_death="Hit by a bus.", flags=[engine.PHOENIX_FLAG], form=form
    )
    return database.get_character()


def test_the_amulet_undoes_a_death_once(character: Character) -> None:
    news = engine.cheat_death(die_with_amulet())
    after = database.get_character()

    assert news is not None
    assert after["alive"]
    assert after["health"] == engine.PHOENIX_HEALTH
    assert engine.PHOENIX_FLAG not in after["flags"]
    assert "cheated_death" in after["flags"]


def test_no_amulet_no_comeback(character: Character) -> None:
    database.set_character(alive=0, cause_of_death="Hit by a bus.")

    assert engine.cheat_death(database.get_character()) is None
    assert not database.get_character()["alive"]


def test_a_frog_never_comes_back_promised_a_mutation(character: Character) -> None:
    for seed in range(COMES_BACK_TO_TRY):
        random.seed(seed)
        news = engine.cheat_death(die_with_amulet(form="frog"))

        assert news is not None
        assert "something new growing" not in news


def test_the_mutation_comeback_really_mutates(character: Character) -> None:
    mutation_texts = [
        text
        for text, changes, _ in engine.DEATH_COMEBACK
        if engine.RANDOM_MUTATION in changes.get("flags", [])
    ]

    for seed in range(COMES_BACK_TO_TRY):
        random.seed(seed)
        news = engine.cheat_death(die_with_amulet())
        assert news is not None

        if any(text in news for text in mutation_texts):
            assert engine.mutations_of(database.get_character())
            return

    raise AssertionError("no seed picked the mutation comeback")
