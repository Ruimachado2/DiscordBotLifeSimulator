"""
The giant snail, the top hat seller and the frozen town: the chains have to
join up, the hats come off at the end, and nobody can be stuck in the ice.
"""

import pytest

import engine
from engine.data.places import HOME
from engine.types import Character, Option

ICE = "frozen_town"


def options(card_id: str) -> list[Option]:
    return engine.RAW_EVENTS[card_id]["options"]


@pytest.mark.parametrize("card_id", ["hats_seller", "hats_everyone", "hats_behaving"])
def test_each_day_of_the_hats_books_the_next(card_id: str) -> None:
    following = engine.RAW_EVENTS[card_id]["followup"]["event"]

    assert engine.RAW_EVENTS[following]["followup_only"]


def test_the_hat_comes_off_whatever_happens_on_collection_day() -> None:
    for each in options("hats_collection"):
        assert "-hat_on" in each["sets"]["flags"]
        assert "-hat_on" in each["failure_sets"]["flags"]


def test_every_way_of_meeting_the_cat_can_end_in_the_ice() -> None:
    for each in options("frozen_striped_cat"):
        sets = [each.get("choice_sets", {}), each.get("failure_sets", {})]

        assert any(one.get("place") == ICE for one in sets)


def test_a_new_arrival_in_the_ice_always_has_a_card(character: Character) -> None:
    character.update(place=ICE, place_day=character["day"])
    possible = [
        card
        for card in engine.RAW_EVENTS.values()
        if card.get("place") == ICE and engine.can_happen(card, character, set())
    ]

    assert len(possible) >= 2


def test_a_failed_way_out_of_the_ice_comes_round_again() -> None:
    for each in options("frozen_cat_again"):
        assert each["failure_followup"]["event"] == "frozen_cat_again"

        if each.get("sets", {}).get("place") != HOME:
            assert each["followup"]["event"] == "frozen_cat_again"


def test_two_ways_home_are_open_to_everyone() -> None:
    free = [
        each
        for each in options("frozen_cat_again")
        if "conditions" not in each and each.get("sets", {}).get("place") == HOME
    ]

    assert len(free) >= 2
