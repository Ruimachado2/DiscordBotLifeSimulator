"""Crossovers told through cards: options that need two systems to meet."""

import engine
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
