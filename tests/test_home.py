"""Saving up for things, and the parents losing patience."""

import database
import engine


def grown_up(character, **changes):
    database.set_character(**{"age": 24, "living": "parents", "money": 0, **changes})
    return database.get_character()


def test_shop_offers_to_save_for_what_costs_too_much(character):
    database.set_character(age=30, money=0)
    options = engine.menu_options("shop", database.get_character())

    assert any(option.get("save_for") for option in options)


def test_buying_the_saved_for_thing_clears_the_goal(character):
    database.set_character(age=30, money=0)
    wanted = next(
        o for o in engine.menu_options("shop", database.get_character()) if "save_for" in o
    )
    engine.start_saving(wanted)
    database.set_character(money=1000)
    key = database.get_savings_goal()[0]
    choice = engine.menu_options("shop", database.get_character(), keys=[key])[0]

    report = engine.take_choice("shop", choice, None, 0, roll=15)

    assert report["goal_reached"]
    assert database.get_savings_goal() is None


def test_parents_change_the_locks_in_the_end(character):
    grown_up(character)
    database.set_parent_days(engine.PARENT_LOCKS_DAYS - 1)
    report = {"story_news": []}

    engine.update_parents(report)

    assert database.get_character()["living"] == "shared"
    assert report["story_news"]


def test_students_are_left_alone(character):
    grown_up(character, flags=["student"])

    engine.update_parents({"story_news": []})

    assert database.get_parent_days() == 0


def test_a_house_is_cheaper_than_renting(character):
    renting = grown_up(character, living="own_place")
    owning = grown_up(character, living="own_place", flags=["home_owner"])

    assert engine.living_cost(owning) < engine.living_cost(renting)
