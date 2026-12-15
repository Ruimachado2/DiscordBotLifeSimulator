"""
Portraits: which characters a card features, who /gallery lists, and
pictures lasting from one life to the next.
"""

import copy

import database
import engine
from engine.types import Character, Event


def card(event_id: str) -> Event:
    return copy.deepcopy(engine.RAW_EVENTS[event_id])


def test_a_folder_features_its_character(character: Character) -> None:
    assert "pib" in engine.featured_portraits(card("demon_bake_off"), character)
    assert "crumbles" in engine.featured_portraits(card("toaster_first_revenge"), character)


def test_an_ambush_features_its_hunter(character: Character) -> None:
    assert engine.featured_portraits(card("ambush_geese"), character) == ["hunter_geese"]


def test_a_placeholder_features_whoever_it_names(character: Character) -> None:
    event = card("demon_bake_off")
    event["id"] = "test_rival_visit"
    event["description"] = "{rival} is at the door."

    featured = engine.featured_portraits(event, character)

    assert "rival" in featured
    assert "mentor" not in featured


def test_the_gallery_counts_appearances(character: Character) -> None:
    event = card("demon_bake_off")

    engine.note_appearances(event, character)
    engine.note_appearances(event, {**character, "day": character["day"] + 3})

    pib = next(person for person in engine.gallery() if person["portrait"] == "pib")

    assert pib["name"] == engine.DEMON_NAME
    assert pib["times"] == 2
    assert pib["first_day"] == character["day"]


def test_someone_who_does_not_exist_yet_is_not_in_the_gallery(character: Character) -> None:
    event = card("demon_bake_off")
    event["id"] = "test_friend_visit"
    event["description"] = "{friend} drops by."

    assert "friend" in engine.featured_portraits(event, character)
    assert "friend" not in engine.note_appearances(event, character)
    assert all(person["portrait"] != "friend" for person in engine.gallery())


def test_a_new_life_empties_the_gallery_but_keeps_pictures(character: Character) -> None:
    engine.note_appearances(card("demon_bake_off"), character)
    database.set_picture("pib", "https://example.com/pib.png")

    engine.new_life(inherit=False)

    assert engine.gallery() == []
    assert database.get_pictures() == {"pib": "https://example.com/pib.png"}

    database.set_picture("pib", None)
    assert database.get_pictures() == {}


def test_playing_a_day_records_who_appeared(character: Character) -> None:
    engine.play_day(card("ambush_geese"), 0, roll=10, omen=None)

    assert [person["portrait"] for person in engine.gallery()] == ["hunter_geese"]
