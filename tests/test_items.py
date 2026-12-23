"""
Taking items away: "-item_any" removes the least valuable item the
character owns, and nothing if they own none.
"""

import engine
from engine.data.items import ITEMS_LEAST_VALUABLE_FIRST, TAKE_ANY_ITEM_FLAG

TAKE_ANY = f"-{TAKE_ANY_ITEM_FLAG}"


def test_every_item_is_ranked_once():
    items = [flag for flag in engine.TRAITS if flag.startswith("item_")]

    assert set(items) <= set(ITEMS_LEAST_VALUABLE_FIRST)
    assert len(ITEMS_LEAST_VALUABLE_FIRST) == len(set(ITEMS_LEAST_VALUABLE_FIRST))
    assert all(item in engine.TRAITS for item in ITEMS_LEAST_VALUABLE_FIRST)


def test_the_least_valuable_item_is_taken(character):
    cheap, mid, dear = ITEMS_LEAST_VALUABLE_FIRST[0], ITEMS_LEAST_VALUABLE_FIRST[10], "item_car"
    character["flags"] = [dear, "famous", cheap, mid]

    assert engine.resolve_item_losses([TAKE_ANY], character) == [f"-{cheap}"]


def test_other_flag_changes_are_kept(character):
    item = ITEMS_LEAST_VALUABLE_FIRST[3]
    character["flags"] = [item]

    assert engine.resolve_item_losses(["famous", TAKE_ANY], character) == ["famous", f"-{item}"]


def test_nothing_is_taken_without_items(character):
    character["flags"] = ["famous"]

    assert engine.resolve_item_losses([TAKE_ANY], character) == []


def test_keep_her_natural_one_takes_an_item(character):
    event = engine.get_event("alien_returned_cow")
    option = next(o for o in event["options"] if o["key"] == "keep_her")
    character["flags"] = ["item_car", "item_napping_trophy"]
    result = engine.resolve_option(option, character, roll=1)

    assert "-item_napping_trophy" in result["flag_changes"]
    assert "-item_car" not in result["flag_changes"]


def test_returning_the_cow_badly_books_the_police():
    event = engine.get_event("alien_cow_police_interview")

    assert event["after"]["event"] == "alien_returned_cow"
    assert event["after"]["outcome"] == "critical_failure"


def test_daisys_secrets_lift_intelligence_to_80_or_100(character):
    event = engine.get_event("alien_returned_cow")
    option = next(o for o in event["options"] if o["key"] == "ask_daisy_what_happened")

    for before, after in ((40, 80), (79, 80), (80, 100), (95, 100)):
        character["intelligence"] = before
        result = engine.resolve_option(option, character, roll=20)

        assert before + result["effects"]["intelligence"] == after
