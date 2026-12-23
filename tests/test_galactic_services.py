"""
Galactic Services (events/galactic_services/): the alien service station
the character can be left behind at, and Glorp's forever-warm pebble that
cold-weather cards notice.
"""

import engine
from engine.data.places import HOME, PLACES
from engine.types import Event, Option

PLACE = "galactic_services"
PEBBLE = "forever_warm_pebble"
LICENCE = "saucer_pilot"
COLD_CARDS = [
    "season_winter_power_cut",
    "season_winter_snowed_in",
    "season_winter_icy_pavement",
    "fitness_new_year_dip",
    "dare_frozen_pond",
]
LEFT_BEHIND_BY = {
    "alien_exchange_student": "ask_where_they_re_really_from",
    "alien_chip_shop_saucer": "ask_for_a_lift_home",
    "alien_stuck_tractor_beam": "stand_in_it_and_enjoy_the_float",
}


def option(card_id: str, key: str) -> Option:
    return next(o for o in engine.RAW_EVENTS[card_id]["options"] if o["key"] == key)


def place_cards() -> list[Event]:
    return [card for card in engine.RAW_EVENTS.values() if card.get("place") == PLACE]


def test_the_place_is_listed_and_lives_in_its_own_folder() -> None:
    assert PLACE in PLACES
    assert place_cards()
    assert all(card["category"] == PLACE for card in place_cards())


def test_only_a_natural_1_leaves_the_character_behind() -> None:
    for card_id, key in LEFT_BEHIND_BY.items():
        chosen = option(card_id, key)

        assert chosen["critical_failure_sets"]["place"] == PLACE
        assert "place" not in chosen.get("sets", {})
        assert "place" not in chosen.get("failure_sets", {})


def test_there_is_a_way_home_that_only_opens_after_a_few_days() -> None:
    way_out = engine.RAW_EVENTS["services_shuttle_home"]

    assert way_out["conditions"]["days_away"]["min"] > 1
    assert any(o.get("sets", {}).get("place") == HOME for o in way_out["options"])


def test_every_way_home_earns_the_achievement_flag_and_one_is_open_to_everyone() -> None:
    options = engine.RAW_EVENTS["services_shuttle_home"]["options"]

    for each in options:
        assert "escaped_galactic_services" in each["sets"]["flags"]

    assert any("conditions" not in each for each in options)


def test_a_saucer_pilot_can_fly_home_from_other_cards() -> None:
    fly_home = [
        (card, each)
        for card in place_cards()
        if card["id"] != "services_shuttle_home"
        for each in card["options"]
        if each.get("sets", {}).get("place") == HOME
    ]

    assert fly_home
    for card, each in fly_home:
        assert each["conditions"]["experiences"] == [LICENCE]
        assert "escaped_galactic_services" in each["sets"]["flags"]
        assert len([o for o in card["options"] if "conditions" not in o]) >= 2


def test_every_pass_of_the_saucer_test_gives_the_licence() -> None:
    for key in ("take_the_lesson_seriously", "try_the_loop_the_loop"):
        sets = option("alien_saucer_driving_test", key)["sets"]

        assert sets["experiences"] == [LICENCE]


def test_helping_glorp_with_homework_changes_academics() -> None:
    homework = option("alien_exchange_student", "help_with_their_homework")

    assert homework["effects"]["academics"]
    assert homework["failure_effects"]["academics"].startswith("-")


def test_the_pebble_comes_from_a_perfect_keep_out_of_the_way() -> None:
    sets = option("alien_exchange_student", "keep_out_of_glorp_s_way")["critical_success_sets"]

    assert sets["flags"] == [PEBBLE]


def test_every_cold_card_has_a_pebble_option_and_two_free_ones() -> None:
    for card_id in COLD_CARDS:
        options = engine.RAW_EVENTS[card_id]["options"]
        pebble = [o for o in options if PEBBLE in o.get("conditions", {}).get("flags", [])]

        assert len(pebble) == 1
        assert len([o for o in options if "conditions" not in o]) >= 2
