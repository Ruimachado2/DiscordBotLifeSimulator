"""Flags that belong to one partner go when that partner leaves."""

import database
import engine
from engine.types import Character


def test_forgiveness_ends_when_the_partner_leaves(character: Character) -> None:
    database.set_character(
        partner="dating", flags=["partner_forgave", "open_relationship", "item_gym"]
    )
    engine.sync_partner()
    assert "partner_forgave" in database.get_character()["flags"]

    database.set_character(partner="single")
    engine.sync_partner()

    flags = database.get_character()["flags"]
    assert "partner_forgave" not in flags
    assert "open_relationship" not in flags
    assert "item_gym" in flags


def test_a_new_ex_does_not_move_in_where_the_old_one_did(character: Character) -> None:
    database.set_character(partner="single", flags=["ex_neighbour", "item_gym"])
    engine.sync_cast()
    assert "ex_neighbour" in database.get_character()["flags"]

    engine.sync_cast({"partner": "Sam"})

    flags = database.get_character()["flags"]
    assert "ex_neighbour" not in flags
    assert "item_gym" in flags
