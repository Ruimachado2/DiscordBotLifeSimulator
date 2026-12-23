"""Officially Deceased: other outcome texts, and calling every hunter off."""

import database
import engine
from engine.data.wanted import HUNTERS


def _option(key: str) -> engine.Option:
    card = engine.get_event("admin_legally_dead")
    assert card
    return next(option for option in card["options"] if option["key"] == key)


def test_being_dead_calls_off_every_hunter_on_a_success(character):
    character["flags"] = [f"wanted_{hunter}" for hunter in HUNTERS]

    changes = engine.resolve_option(_option("enjoy_being_dead"), character, roll=20)

    assert set(changes["flag_changes"]) == {f"-wanted_{hunter}" for hunter in HUNTERS}


def test_a_failure_leaves_the_hunters_looking(character):
    character["flags"] = [f"wanted_{hunter}" for hunter in HUNTERS]

    changes = engine.resolve_option(_option("enjoy_being_dead"), character, roll=1)

    assert changes["flag_changes"] == []


def test_only_someone_with_a_partner_or_ex_hears_them_speak(character):
    option = _option("attend_your_own_funeral")
    # A total this low is a high failure, whatever the modifiers.
    roll = 2

    alone = engine.resolve_option(option, character, roll=roll)
    assert "{partner}" not in alone["narrative"] and "{ex}" not in alone["narrative"]

    character["partner"] = "dating"
    assert "{partner}" in engine.resolve_option(option, character, roll=roll)["narrative"]

    database.save_person("ex", "Sam", 0, True)
    assert "{ex}" in engine.resolve_option(option, character, roll=roll)["narrative"]


def test_a_haunting_can_be_exorcised(character):
    card = engine.get_event("activity_exorcism")
    assert card
    character["flags"] = ["haunted"]

    for option in card["options"]:
        assert "-haunted" in engine.resolve_option(option, character, roll=20)["flag_changes"]
        assert "-haunted" not in engine.resolve_option(option, character, roll=1)["flag_changes"]


def test_the_exorcism_is_only_an_activity_while_haunted(character):
    def offered() -> bool:
        choices = engine.menu_choices("activity", character)
        return any(choice["event_id"] == "activity_exorcism" for choice in choices)

    assert not offered()

    character["flags"] = ["haunted"]

    assert offered()
