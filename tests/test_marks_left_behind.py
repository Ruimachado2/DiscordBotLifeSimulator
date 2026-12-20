"""
Daredevil stunts, pets, keepsakes and healing: choices from daredevils to
frog that leave something behind.
"""

import copy

import engine
from engine.types import Character, Event, Option


def option(event_id: str, label: str) -> Option:
    event: Event = copy.deepcopy(engine.RAW_EVENTS[event_id])
    return next(o for o in event["options"] if o["label"] == label)


def test_a_perfect_jetpack_flight_keeps_the_jetpack(character: Character) -> None:
    throttle = option("dare_leaf_blower_jetpack", "Full throttle")

    perfect = engine.resolve_option(throttle, character, roll=20)
    good = engine.resolve_option(throttle, character, roll=17)

    assert "item_leaf_blower_jetpack" in perfect["flag_changes"]
    assert "item_leaf_blower_jetpack" not in good["flag_changes"]


def test_every_keepsake_from_these_cards_is_a_real_trait() -> None:
    for flag in (
        "item_leaf_blower_jetpack",
        "item_frog_ring",
        "item_fridge_lifters_belt",
        "item_golden_turnip",
        "item_uncle_rons_caravan",
    ):
        assert flag in engine.TRAITS, flag


def test_a_stunt_that_works_makes_you_more_daring_and_one_that_fails_scares_you() -> None:
    dive = option("dare_pier_dive", "Do a swan dive")

    assert dive["sets"]["personality"] == {"daring": "+1"}
    assert dive["failure_sets"]["personality"] == {"daring": "-1"}


def test_the_physio_and_a_proper_rest_both_heal_an_injury() -> None:
    heal = f"-{engine.HEAL_ANY_INJURY_FLAG}"

    for label in ("See a physio", "Rest it properly"):
        assert heal in option("fitness_gym_injury", label)["sets"]["flags"], label


def test_finishing_the_fun_run_is_remembered(character: Character) -> None:
    run = option("fitness_fun_run", "Run the full 10K")

    done = engine.resolve_option(run, character, roll=20)

    assert "ran_a_10k" in done["experience_changes"]
