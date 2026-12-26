"""The witch: stealing her powers and turning people into frogs."""

import random

import database
import engine
from engine.data.cast import FROGGED, MET
from engine.data.witch import FROG_OPTION_KEY

GRIMOIRE = "cast_witch_grimoire"
PLAIN_CARD = "cast_tree_poetry_night"
NATURAL_1, NATURAL_20, SURE_SUCCESS, SURE_FAILURE = 1, 20, 19, 2


def powered(character: engine.Character) -> engine.Character:
    """The character, with the witch's powers."""

    database.set_character(flags=[*character["flags"], engine.WITCH_FLAG])
    return database.get_character()


def frog_index(event: engine.Event, character: engine.Character) -> int | None:
    for index, option in enumerate(engine.available_options(event, character)):
        if option.get("key") == FROG_OPTION_KEY:
            return index

    return None


def meet(role: str) -> None:
    database.save_person(role, "Derek", 0, MET)


def test_only_a_natural_20_steals_the_powers(character: engine.Character) -> None:
    for option in engine.get_event(GRIMOIRE)["options"]:
        for roll in range(1, 20):
            result = engine.resolve_option(option, character, roll=roll)
            assert engine.WITCH_FLAG not in result["flag_changes"]

    result = engine.resolve_option(
        engine.get_event(GRIMOIRE)["options"][0], character, roll=NATURAL_20
    )
    assert engine.WITCH_FLAG in result["flag_changes"]


def test_frog_option_needs_the_powers(character: engine.Character) -> None:
    event = engine.get_event(PLAIN_CARD)

    assert frog_index(event, character) is None
    assert frog_index(event, powered(character)) is not None


def test_frogging_a_cast_member_is_for_good(character: engine.Character) -> None:
    random.seed(1)
    meet("rival")
    character = powered(character)
    event = engine.get_event(PLAIN_CARD)
    index = frog_index(event, character)
    assert index is not None
    label = engine.available_options(event, character)[index]["label"]

    engine.play_day(event, index, roll=SURE_SUCCESS, omen=None)

    assert database.get_cast()["rival"]["met"] == FROGGED
    # The results of the day still show the same target.
    assert engine.available_options(event, character)[index]["label"] == label


def test_the_spell_can_bounce_back(character: engine.Character) -> None:
    character = powered(character)
    option = engine.available_options(engine.get_event(PLAIN_CARD), character)
    spell = next(o for o in option if o.get("key") == FROG_OPTION_KEY)

    bounced = engine.resolve_option(spell, character, roll=SURE_FAILURE)
    assert bounced["sets"]["form"] == "frog"
    assert f"-{engine.WITCH_FLAG}" not in bounced["flag_changes"]

    disaster = engine.resolve_option(spell, character, roll=NATURAL_1)
    assert disaster["sets"]["form"] == "frog"
    assert f"-{engine.WITCH_FLAG}" in disaster["flag_changes"]


def test_no_spells_for_a_frog(character: engine.Character) -> None:
    database.set_character(form="frog")

    assert frog_index(engine.get_event(PLAIN_CARD), powered(database.get_character())) is None
