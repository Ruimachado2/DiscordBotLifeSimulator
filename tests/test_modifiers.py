"""
Roll modifiers and odds (engine/modifiers.py): how stats add to the
D20, the cap on modifiers, and the wild ones that ignore it.
"""

import pytest

import engine
from engine.types import Character, Option


def make_option(checks: dict[str, int] | None = None, difficulty: str = "normal") -> Option:
    """A plain option that checks the given stats."""

    option: Option = {"label": "Try it", "description": "Have a go.", "effects": {}}

    if checks:
        option["checks"] = checks
    option["difficulty"] = difficulty
    return option


# The cap


def test_modifiers_are_capped_both_ways() -> None:
    big = [("Lucky", engine.MAX_MODIFIER), ("Very lucky", engine.MAX_MODIFIER)]
    awful = [("Cursed", -engine.MAX_MODIFIER), ("Doomed", -engine.MAX_MODIFIER)]

    assert engine.total_modifier(big) == engine.MAX_MODIFIER
    assert engine.total_modifier(awful) == -engine.MAX_MODIFIER


def test_modifiers_under_the_cap_add_up() -> None:
    assert engine.total_modifier([("A", 2), ("B", -1), ("C", 1)]) == 2
    assert engine.total_modifier([]) == 0


def test_wild_modifiers_ignore_the_cap() -> None:
    modifiers = [
        ("Lucky", engine.MAX_MODIFIER + 3),
        (f"{engine.WILD_MARK} Chaos", 4),
    ]
    assert engine.total_modifier(modifiers) == engine.MAX_MODIFIER + 4


def test_option_modifier_adds_difficulty_after_the_cap(character: Character) -> None:
    extra = [("Huge omen", engine.MAX_MODIFIER * 3)]
    easy_bonus = engine.DIFFICULTY["easy"][1]
    hard_bonus = engine.DIFFICULTY["hard"][1]

    easy = engine.option_modifier(make_option(difficulty="easy"), character, extra)
    hard = engine.option_modifier(make_option(difficulty="hard"), character, extra)

    assert easy == engine.MAX_MODIFIER + easy_bonus
    assert hard == engine.MAX_MODIFIER + hard_bonus


def test_capped_roll_is_reported(character: Character) -> None:
    option: Option = {
        **make_option(),
        "critical_failure": "a",
        "failure": "b",
        "mild_failure": "c",
        "mild_success": "d",
        "success": "e",
        "critical_success": "f",
    }
    extra = [("Huge omen", engine.MAX_MODIFIER + 2)]
    result = engine.resolve_option(option, character, roll=10, extra_modifiers=extra)

    assert result["modifier"] == engine.MAX_MODIFIER
    assert result["modifier_capped"] is True


# Stats on a roll


@pytest.mark.parametrize(
    ("money", "score"),
    [(-1, -3), (0, -2), (19, -2), (20, -1), (49, -1), (50, 0), (149, 0), (150, 1), (600, 3)],
)
def test_money_score_bands(money: int, score: int) -> None:
    assert engine.money_score(money) == score


def test_money_score_never_drops_as_money_grows() -> None:
    scores = [engine.money_score(money) for money in range(-100, 1000, 5)]
    assert scores == sorted(scores)


def test_stat_score_is_zero_at_average_and_symmetrical() -> None:
    assert engine.stat_score("intelligence", 50) == 0
    assert engine.stat_score("social", 80) == -engine.stat_score("social", 20)
    assert engine.stat_score("health", 100) > engine.stat_score("health", 65) > 0


def test_average_character_has_no_modifiers(character: Character) -> None:
    assert engine.roll_modifiers(make_option({"intelligence": 1}), character) == []


def test_checked_stat_helps_or_hurts(character: Character) -> None:
    option = make_option({"intelligence": 1})

    character["intelligence"] = 95
    assert engine.option_modifier(option, character) > 0

    character["intelligence"] = 5
    assert engine.option_modifier(option, character) < 0


def test_negative_check_turns_it_around(character: Character) -> None:
    character["intelligence"] = 95
    assert engine.option_modifier(make_option({"intelligence": -1}), character) < 0


def test_heavy_stress_hurts_every_roll(character: Character) -> None:
    character["stress"] = 80
    assert ("Overwhelmed by stress", -2) in engine.roll_modifiers(make_option(), character)


def test_fitness_only_counts_when_health_is_checked(character: Character) -> None:
    character["fitness"] = engine.FITNESS_TO_BE_FIT

    physical = engine.roll_modifiers(make_option({"health": 1}), character)
    clever = engine.roll_modifiers(make_option({"intelligence": 1}), character)

    assert ("In great shape", engine.FITNESS_ROLL_BONUS) in physical
    assert all(reason != "In great shape" for reason, _ in clever)
