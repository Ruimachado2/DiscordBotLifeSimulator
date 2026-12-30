"""Going back, by choice, to places already visited."""

import database
import engine


def trips(character_changes):
    database.set_character(age=30, money=500, **character_changes)
    options = engine.menu_options("activity", database.get_character())
    return {o["sets"]["place"]: o for o in options if o.get("sets", {}).get("place")}


def test_a_place_never_seen_is_not_offered(character):
    assert trips({}) == {}


def test_having_been_there_offers_a_trip_and_takes_them(character):
    database.add_experience("been_flumpania", 1)
    choice = trips({})["flumpania"]

    report = engine.take_choice("activity", choice, None, 0, roll=15)

    assert report["character_after"]["place"] == "flumpania"
    assert "return_visit" in report["character_after"]["flags"]
    assert report["place_news"]


def test_the_wardrobe_stays_behind_when_they_move(character):
    database.add_experience("been_lintwold", 1)

    assert "lintwold" not in trips({})
    assert "lintwold" in trips({"flags": ["wardrobe_here"]})


def test_galactic_services_needs_a_saucer(character):
    database.add_experience("been_galactic_services", 1)
    database.add_experience("saucer_pilot", 1)

    assert "galactic_services" not in trips({})
    assert "galactic_services" in trips({"flags": ["item_saucer"]})


def test_the_saucer_is_a_secret_until_it_can_be_earned(character):
    database.set_character(age=30, money=0)
    here = database.get_character()
    shown = [o["label"] for o in engine.menu_options("shop", here)]
    shown += [o["label"] for o, _ in engine.menu_locked("shop", here)]

    assert not any("saucer" in label for label in shown)
