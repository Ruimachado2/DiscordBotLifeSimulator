"""The Sad Moon's Second Thought: another go at a natural 1."""

import random

import database
import engine

OPTION = {
    "label": "Have a go",
    "critical_failure": "1",
    "failure": "f",
    "mild_failure": "mf",
    "mild_success": "ms",
    "success": "s",
    "critical_success": "20",
    "checks": {},
    "effects": {"happiness": "+S"},
}


def roll_a_one(character):
    """Roll a forced natural 1, then save its flag changes."""

    result = engine.resolve_option(OPTION, character, roll=1)
    flags = engine.apply_flag_changes(character["flags"], result["flag_changes"])
    database.set_character(flags=flags)
    return result, database.get_character()


def test_a_natural_one_is_rolled_again(character):
    database.set_character(flags=[engine.SECOND_THOUGHT_FLAG])
    random.seed(1)
    result = engine.resolve_option(OPTION, database.get_character(), roll=1)

    assert result["roll"] != 1
    assert result["second_thought"]
    assert result["narrative"].startswith(result["second_thought"])


def test_it_fades_after_its_last_use(character):
    database.set_character(flags=[engine.SECOND_THOUGHT_FLAG])
    owner = database.get_character()
    random.seed(1)

    for use in range(engine.SECOND_THOUGHT_USES):
        assert engine.SECOND_THOUGHT_FLAG in owner["flags"], use
        result, owner = roll_a_one(owner)
        assert result["second_thought"]

    assert engine.SECOND_THOUGHT_FLAG not in owner["flags"]
    assert not set(engine.SECOND_THOUGHT_USED_FLAGS) & set(owner["flags"])


def test_other_rolls_use_nothing(character):
    database.set_character(flags=[engine.SECOND_THOUGHT_FLAG])
    result = engine.resolve_option(OPTION, database.get_character(), roll=2)

    assert result["roll"] == 2
    assert not result["second_thought"]
    assert not result["flag_changes"]


def test_without_it_a_one_stands(character):
    result = engine.resolve_option(OPTION, character, roll=1)

    assert result["level"] == engine.CRITICAL_FAILURE
