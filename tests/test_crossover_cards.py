"""Crossovers told through cards: options that need two systems to meet."""

from datetime import date

import pytest

import database
import engine
from engine.daily import health_upkeep, item_upkeep
from engine.places import send_home_if_stranded
from engine.types import Character
from events import EVENTS


def _labels(event_id: str, character: Character) -> list[str]:
    event = next(event for event in EVENTS if event["id"] == event_id)
    return [option["label"] for option in engine.available_options(event, character)]


def test_only_a_gilled_character_can_swim_through_the_flood(character: Character) -> None:
    swim = "Swim down and save the good stuff"
    assert swim not in _labels("disaster_fight_the_flood", character)

    character["flags"].append("mut_gills")
    assert swim in _labels("disaster_fight_the_flood", character)


def test_a_famous_face_is_found_more_often(character: Character) -> None:
    before = engine.ambush_chance("cult", character)

    character["flags"].append("signed_rockstar")

    assert engine.ambush_chance("cult", character) > before
    assert engine.ambush_chance("geese", character) == before


def test_a_plant_person_wilts_where_there_is_no_sun(character: Character) -> None:
    character["flags"].append("mut_photosynthesis")
    character["health"] = 50
    at_home = health_upkeep(character)
    assert any(changes.get("health", 0) > 0 for _, changes in at_home)

    character["place"] = "lintwold"

    nights = health_upkeep(character)
    assert sum(changes.get("health", 0) for _, changes in nights) < 0
    assert not any(changes.get("money") for _, changes in item_upkeep(character))


def test_the_full_moon_mends_an_injury(character: Character) -> None:
    database.set_character(form="werewolf", flags=["inj_bad_knee"])
    event = next(event for event in EVENTS if event["id"] == "wolf_full_moon")

    engine.play_day(event, 0, roll=12)

    assert "inj_bad_knee" not in database.get_character()["flags"]


def test_a_witch_gets_plus_eight_on_friday_the_13th(character: Character) -> None:
    friday = date(2026, 11, 13)
    omen = engine.omen_for(character, friday)
    assert omen and omen["modifier"] < 0

    database.set_character(flags=["witch_powers"])
    omen = engine.omen_for(database.get_character(), friday)

    assert omen and engine.total_modifier(engine.omen_modifiers(omen)) == 8
    assert engine.omen_by_id(omen["id"]) == omen


@pytest.mark.parametrize("place", ["flumpania", "lintwold", "toadstool_dream"])
def test_a_frog_is_never_stranded_without_a_card(character: Character, place: str) -> None:
    database.set_character(form="frog", place=place)

    send_home_if_stranded(database.get_character())

    assert engine.choose_event()["id"]


def test_an_artefact_can_be_given_away(character: Character) -> None:
    database.set_character(flags=["item_artefact_lute", "item_car"])
    event = next(event for event in EVENTS if event["id"] == "altar_artefact_wanted")

    engine.play_day(event, 0, roll=12)

    flags = database.get_character()["flags"]
    assert "item_artefact_lute" not in flags
    assert "item_car" in flags
