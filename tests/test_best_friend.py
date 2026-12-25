"""One best friend at a time: a natural 20 can give one, and the first stays."""

import json

import database
import engine
from engine.rolls import CRITICAL_SUCCESS


def glorp_option():
    event = engine.get_event("alien_exchange_student")
    return next(o for o in event["options"] if o["label"] == "Show Glorp around school")


def test_a_natural_twenty_gives_a_named_best_friend(character):
    result = engine.resolve_option(glorp_option(), character, roll=20)

    assert result["level"] == CRITICAL_SUCCESS
    assert "best_friend" in result["flag_changes"]
    assert result["friend_name"] == "Glorp"


def test_the_first_best_friend_stays(character):
    character["flags"] = ["best_friend"]
    option = glorp_option()

    result = engine.resolve_option(option, character, roll=20)

    assert result["friend_name"] is None
    assert result["narrative"] == option["text_variants"][0]["critical_success"]


def test_the_name_is_saved(character):
    database.set_character(flags=["best_friend"])
    engine.name_best_friend("Glorp")

    names = engine.sync_names()

    assert names["friend"] == "Glorp"
    assert json.loads(database.get_character()["cast_names"])["friend"] == "Glorp"
