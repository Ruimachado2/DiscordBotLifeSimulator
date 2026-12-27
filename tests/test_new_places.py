"""
The six places away from home added together: 1987, Little Bracing Open
Prison, the Goose King's Court, Muddle Junction, the SS Second Helping and
Sub-Basement 9. Each needs a way in, a way out nobody can miss, and its own
rule to keep working.
"""

import pytest

import database
import engine
from engine.data.places import HOME, PLACES
from engine.types import Character, Event, Option

# Each place: (cards that lead there, its way out, the flag for getting home)
JOURNEYS = {
    "year_1987": (
        ["time_door_marked_1987", "time_karaoke_1987"],
        "y1987_cupboard_hums",
        "escaped_1987",
    ),
    "open_prison": (
        ["crisis_day_in_court", "ambush_governor"],
        "prison_parole_board",
        "served_time",
    ),
    "goose_court": (
        ["geese_royal_summons", "geese_royal_warrant"],
        "goose_court_royal_audience",
        "left_goose_court",
    ),
    "muddle_junction": (["bus_all_change"], "junction_a_train", "left_muddle_junction"),
    "endless_cruise": (["travel_raffle_cruise"], "cruise_port_of_call", "left_the_cruise"),
    "sub_basement": (["admin_lift_goes_down"], "basement_fire_drill", "left_sub_basement"),
}
STAMPS = {"stamp_green", "stamp_moss", "stamp_invisible"}


def option(card_id: str, key: str) -> Option:
    return next(o for o in engine.RAW_EVENTS[card_id]["options"] if o["key"] == key)


def place_cards(place: str) -> list[Event]:
    return [card for card in engine.RAW_EVENTS.values() if card.get("place") == place]


def all_sets(each: Option) -> list[dict]:
    return [value for field, value in each.items() if field == "sets" or field.endswith("_sets")]


def ways_home(card_id: str) -> list[Option]:
    options = engine.RAW_EVENTS[card_id]["options"]
    return [o for o in options if o.get("sets", {}).get("place") == HOME]


@pytest.mark.parametrize("place", JOURNEYS)
def test_a_place_is_listed_and_its_cards_live_in_its_own_folder(place: str) -> None:
    assert place in PLACES
    assert len(place_cards(place)) >= 6
    assert all(card["category"] == place for card in place_cards(place))


@pytest.mark.parametrize("place", JOURNEYS)
def test_every_way_in_leads_there(place: str) -> None:
    for card_id in JOURNEYS[place][0]:
        options = engine.RAW_EVENTS[card_id]["options"]

        assert any(sets.get("place") == place for o in options for sets in all_sets(o)), card_id


@pytest.mark.parametrize("place", JOURNEYS)
def test_the_way_out_is_open_to_everyone_after_a_few_days(place: str) -> None:
    _, way_out, flag = JOURNEYS[place]
    home = ways_home(way_out)

    assert engine.RAW_EVENTS[way_out]["conditions"]["days_away"]["min"] >= 2
    assert any("conditions" not in each for each in home)
    assert all(flag in each["sets"]["flags"] for each in home)


@pytest.mark.parametrize("place", JOURNEYS)
def test_a_new_arrival_always_has_a_card(place: str, character: Character) -> None:
    character.update(place=place, place_day=character["day"])
    possible = [card for card in place_cards(place) if engine.can_happen(card, character, set())]

    assert len(possible) >= 2


def test_what_the_character_does_in_1987_comes_back_at_home() -> None:
    sequels = {
        "y1987_young_pemberton": {"time_pemberton_remembers", "time_pemberton_still_cross"},
        "y1987_savings_book": {"time_savings_matured"},
        "y1987_time_capsule": {"time_capsule_opened"},
    }

    for source, cards in sequels.items():
        for card_id in cards:
            card = engine.RAW_EVENTS[card_id]
            after = card["after"] if isinstance(card["after"], list) else [card["after"]]

            assert card.get("place", HOME) == HOME
            assert {entry["event"] for entry in after} == {source}


def test_the_tunnel_makes_the_governor_hunt_and_parole_does_not() -> None:
    for each in ways_home("prison_tunnel_night"):
        assert "wanted_governor" in each["sets"]["flags"]

    for each in ways_home("prison_parole_board"):
        assert "wanted_governor" not in each["sets"]["flags"]


@pytest.mark.parametrize("card_id", ["prison_tunnel_night", "prison_parole_board"])
def test_leaving_prison_forgets_the_tunnel(card_id: str) -> None:
    for each in ways_home(card_id):
        assert "-tunnel_started" in each["sets"]["flags"]


def test_giving_up_to_the_governor_ends_the_hunt_whatever_the_roll() -> None:
    give_up = option("ambush_governor", "go_back_and_finish_properly")

    assert "-wanted_governor" in give_up["sets"]["flags"]
    assert "-wanted_governor" in give_up["failure_sets"]["flags"]
    assert give_up["failure_sets"]["place"] == "open_prison"


def test_standing_with_the_geese_decides_how_court_goes(character: Character) -> None:
    character["place"] = "goose_court"
    bow = option("goose_court_arrival", "bow_lower_than_you_ve_ever_bowed")
    totals = []

    for standing in (-8, 0, 8):
        database.set_reputation("geese", standing)
        totals.append(engine.total_modifier(engine.roll_modifiers(bow, character)))

    assert totals == sorted(totals)
    assert len(set(totals)) == len(totals)


def test_a_passenger_out_of_money_is_put_ashore_whatever_happens(character: Character) -> None:
    card = engine.RAW_EVENTS["cruise_account_suspended"]
    character.update(place="endless_cruise", place_day=character["day"] - 1, money=0)

    assert engine.can_happen(card, character, set())
    for each in card["options"]:
        assert each["sets"]["place"] == HOME
        assert each["failure_sets"]["place"] == HOME


def test_each_stamp_has_its_own_counter_and_all_three_open_the_last_one() -> None:
    for stamp, counter in {
        "stamp_green": "basement_green_counter",
        "stamp_moss": "basement_moss_archive",
        "stamp_invisible": "basement_invisible_stamp",
    }.items():
        card = engine.RAW_EVENTS[counter]

        assert card["conditions"]["flags"] == [f"-{stamp}"]
        assert all(each["sets"]["flags"] == [stamp] for each in card["options"])

    assert set(engine.RAW_EVENTS["basement_exit_counter"]["conditions"]["flags"]) == STAMPS


@pytest.mark.parametrize("card_id", ["basement_exit_counter", "basement_fire_drill"])
def test_the_stamps_stay_downstairs(card_id: str) -> None:
    for each in ways_home(card_id):
        assert {f"-{stamp}" for stamp in STAMPS} <= set(each["sets"]["flags"])
