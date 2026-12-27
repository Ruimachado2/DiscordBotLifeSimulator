"""The Flask of Hindsight and the Never-Quite-Dark Star."""

import database
import engine


def test_the_flask_stops_mishaps(character):
    database.set_character(flags=[engine.FLASK_FLAG])

    assert engine.mishap_chance(database.get_character(), 1) == 0


def test_the_flask_stops_new_injuries_but_allows_healing(character):
    injury = engine.INJURIES[0]
    database.set_character(flags=[engine.FLASK_FLAG])
    owner = database.get_character()

    assert engine.resolve_injuries([injury], owner, engine.CRITICAL_FAILURE, {}) == []
    assert engine.resolve_injuries([f"-{injury}"], owner, engine.CRITICAL_SUCCESS, {}) == [
        f"-{injury}"
    ]


def test_the_star_halves_gloom(character):
    database.set_character(happiness=0, stress=0, flags=[engine.STAR_FLAG])
    owner = database.get_character()
    gained = [engine.next_gloom({**owner, "day": day}) - owner["gloom"] for day in (1, 2)]

    assert sum(gained) == 1


def test_the_star_stops_a_day_ending_too_low(character):
    database.set_character(happiness=0, flags=[engine.STAR_FLAG])
    event = engine.get_event("alien_lost_property_glove")
    report = engine.play_day(event, 0, roll=10)

    assert report["character_after"]["happiness"] >= engine.STAR_HAPPINESS_MIN
