"""
The mushroom ring and the toadstool dream (events/mushrooms/): the story
must carry on whatever the dice say, and nobody can be left stuck in it.
"""

import engine
from engine.data.places import HOME, PLACES
from engine.types import Character, Event

PLACE = "toadstool_dream"
RING = "shroom_ring"
FINALE = "shroom_grand_cap"
SAFETY_NET = "shroom_adrift"


def dream_cards() -> list[Event]:
    return [card for card in engine.RAW_EVENTS.values() if card.get("place") == PLACE]


def test_only_the_purple_mushroom_starts_the_dream_and_it_always_does() -> None:
    for option in engine.RAW_EVENTS[RING]["options"]:
        if option["key"] in (
            "eat_the_purple_one",
            "give_each_head_its_own_mushroom",
        ):  # both eat purple
            assert option["sets"]["place"] == option["failure_sets"]["place"] == PLACE
            assert option["followup"] == option["failure_followup"]
        else:
            assert "place" not in option.get("sets", {})
            assert "followup" not in option


def test_every_dream_card_leads_on_or_home_whatever_happens() -> None:
    for card in dream_cards():
        for option in card["options"]:
            for result, booked in (("sets", "followup"), ("failure_sets", "failure_followup")):
                goes_home = option.get(result, {}).get("place") == HOME
                carries_on = booked in option

                assert goes_home or carries_on, f"{card['id']}: {option['label']}"

                if carries_on:
                    assert engine.RAW_EVENTS[option[booked]["event"]]["place"] == PLACE


def test_a_lost_story_still_has_a_way_home() -> None:
    card = engine.RAW_EVENTS[SAFETY_NET]

    assert not card.get("followup_only")
    assert not card.get("conditions")
    assert not card.get("once")


def test_the_finale_clears_the_favours_and_marks_the_visit() -> None:
    for option in engine.RAW_EVENTS[FINALE]["options"]:
        for result in ("sets", "failure_sets"):
            flags = option[result]["flags"]

            assert "met_the_grand_cap" in flags
            assert "-shroom_teaspoon_owes" in flags
            assert "-shroom_wedding_favour" in flags


def test_the_dream_is_one_afternoon() -> None:
    assert PLACES[PLACE]["time_stands_still"]


def test_nobody_welcomes_them_home_from_a_dream(character: Character) -> None:
    before: Character = {**character, "place": PLACE}
    report = {"character_before": before, "depression": None, "event": {}}

    assert "home" not in engine.reaction_triggers(report, character)  # type: ignore[arg-type]

    report["character_before"] = {**character, "place": "lintwold"}

    assert "home" in engine.reaction_triggers(report, character)  # type: ignore[arg-type]
