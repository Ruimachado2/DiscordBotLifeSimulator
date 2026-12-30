"""
Keepsakes, pets, hunters and standing that choices from gym_chads to
zombie leave behind.
"""

import copy

import engine
from engine.types import Event, Option


def option(event_id: str, label: str) -> Option:
    event: Event = copy.deepcopy(engine.RAW_EVENTS[event_id])
    return next(o for o in event["options"] if o["label"] == label)


def test_every_keepsake_from_these_cards_is_a_real_trait() -> None:
    for flag in (
        "item_nans_costume",
        "item_show_rosette",
        "item_turbo_scooter",
        "item_deaths_silver_token",
        "item_napping_trophy",
    ):
        assert flag in engine.TRAITS, flag


def test_a_perfect_agility_round_wins_the_rosette_but_a_good_one_does_not() -> None:
    agility = option("wolf_dog_show", "Do the agility course")

    assert "item_show_rosette" in agility["critical_success_sets"]["flags"]
    assert "critical_failure_sets" not in agility


def test_the_goose_herder_calms_the_geese() -> None:
    respect = option("job_goose_herder", "Earn the lead goose's respect")

    assert "-wanted_geese" in respect["sets"]["flags"]


def test_a_bad_day_with_the_goose_referee_makes_the_geese_wanted() -> None:
    argue = option("sport_goose_refereed_rugby", "Argue with the goose")

    assert "wanted_geese" in argue["critical_failure_sets"]["flags"]


def test_the_dinosaur_and_the_goat_guide_become_pets() -> None:
    assert option("time_shed_dinosaur", "Keep it as a pet")["sets"]["pets"] == "+1"
    assert option("travel_gap_year_goat", "Hire the goat as a guide")["sets"]["pets"] == "+1"
