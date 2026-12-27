"""Who the recurring cast are called."""

import database
import engine
from engine.data.cast import CAST, MET, NOT_MET


def test_the_same_person_every_life(character):
    engine.sync_cast()
    cast = database.get_cast()

    for role, info in CAST.items():
        if "name" in info:
            assert cast[role]["name"] == info["name"]


def test_only_the_rival_ex_and_boss_change():
    assert {role for role, info in CAST.items() if "name" not in info} == {"rival", "ex", "boss"}


def test_a_life_already_underway_takes_the_new_name(character):
    database.save_person("neighbour", "Old Ron", 3, MET)
    engine.sync_cast()

    person = database.get_cast()["neighbour"]
    assert person == {**person, "name": CAST["neighbour"]["name"], "opinion": 3, "met": MET}


def test_losing_the_job_forgets_the_boss(character):
    engine.sync_cast()
    boss = database.get_cast()["boss"]
    database.save_person("boss", boss["name"], 3, MET)

    database.set_character(flags=[engine.JOB_FLAG])
    engine.sync_cast()
    assert database.get_cast()["boss"]["met"] == MET

    database.set_character(flags=[])
    engine.sync_cast()
    after = database.get_cast()["boss"]
    assert after["met"] == NOT_MET and after["opinion"] == 0
