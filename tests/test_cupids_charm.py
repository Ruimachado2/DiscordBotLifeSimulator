"""
Cupid's Charm: an owner rolls a natural 20 on love options (and only on those).
"""

import database
import engine
from engine.types import Character, Option


def option_in(category: str) -> Option:
    """A simple option that belongs to the given category."""

    texts = {name: name for name in engine.OUTCOME_TEXTS.values()}
    return {
        "label": "Try",
        "category": category,
        "checks": {"social": 1},
        "effects": {"happiness": "+S"},
        **texts,
    }  # type: ignore[typeddict-item]


def test_owner_always_rolls_20_on_love_options(character: Character) -> None:
    database.set_character(flags=[engine.CUPIDS_CHARM_FLAG])
    owner = database.get_character()

    for category in engine.CUPIDS_CHARM_CATEGORIES:
        for _ in range(20):
            result = engine.resolve_option(option_in(category), owner)
            assert result["roll"] == 20
            assert result["level"] == engine.CRITICAL_SUCCESS


def test_the_charm_only_works_on_love(character: Character) -> None:
    database.set_character(flags=[engine.CUPIDS_CHARM_FLAG])
    owner = database.get_character()
    rolls = {engine.resolve_option(option_in("work"), owner)["roll"] for _ in range(200)}

    assert len(rolls) > 1


def test_without_the_charm_the_dice_are_fair(character: Character) -> None:
    rolls = {
        engine.resolve_option(option_in("relationships"), character)["roll"] for _ in range(200)
    }

    assert len(rolls) > 1
