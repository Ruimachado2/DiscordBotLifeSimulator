"""Who the recurring cast are called."""

import database
import engine
from engine.data.cast import CAST, MET


def test_the_same_person_every_life(character):
    engine.sync_cast()
    cast = database.get_cast()

    for role, info in CAST.items():
        if "name" in info:
            assert cast[role]["name"] == info["name"]


def test_only_the_rival_and_ex_change():
    assert {role for role, info in CAST.items() if "name" not in info} == {"rival", "ex"}


def test_a_life_already_underway_takes_the_new_name(character):
    database.save_person("neighbour", "Old Ron", 3, MET)
    engine.sync_cast()

    person = database.get_cast()["neighbour"]
    assert person == {**person, "name": CAST["neighbour"]["name"], "opinion": 3, "met": MET}
