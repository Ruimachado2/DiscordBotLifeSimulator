"""
The crazy scientist, the miniature form and Thimbledown, the village in
the long grass.
"""

import database
import engine
from engine.data.places import HOME
from engine.types import Character, Event, Option

FORM = "miniature"
PLACE = "thimbledown"


def cards_in(category: str) -> list[Event]:
    return [card for card in engine.RAW_EVENTS.values() if card["category"] == category]


def option_sets(option: Option) -> list[dict]:
    return [value for field, value in option.items() if field.endswith("_sets")] + [
        option.get("sets", {})
    ]


def test_every_village_card_is_only_for_the_miniature() -> None:
    assert cards_in(PLACE)

    for card in cards_in(PLACE):
        assert card["place"] == PLACE
        assert card["forms"] == [FORM]


def test_growing_big_in_the_village_always_sends_them_home() -> None:
    """A full-sized character left in the village would have no cards at all."""

    for card in cards_in(PLACE):
        for option in card["options"]:
            for sets in option_sets(option):
                if "form" in sets:
                    assert sets["place"] == HOME


def test_the_shrink_ray_is_the_way_in(character: Character) -> None:
    ray = engine.RAW_EVENTS["cast_scientist_shrink_ray"]

    for option in ray["options"]:
        shrinking = [sets for sets in option_sets(option) if sets.get("form") == FORM]
        assert shrinking, option["key"]


def test_the_miniature_always_has_something_to_do(character: Character) -> None:
    database.save_person("scientist", "Professor Zapp", 0, 1)

    for place in (HOME, PLACE):
        character.update(form=FORM, place=place, place_day=character["day"])
        events, rule = engine.eligible_events(character, set(), set())

        assert rule == "normal"
        assert all(FORM in event.get("forms", []) for event in events)


def test_there_is_a_way_back_at_home_and_from_the_village() -> None:
    for card_id in ("miniature_back_to_size", "thimbledown_way_home"):
        options = engine.RAW_EVENTS[card_id]["options"]

        assert any(o.get("sets", {}).get("form") == "human" for o in options)
