"""
Daily life (engine/daily.py): debt and what it costs, parents helping
out, wages, stats settling back and the chance of dying of old age.
"""

import engine
from engine.types import Character, Upkeep


def toll(lines: list[Upkeep], reason: str) -> dict[str, int] | None:
    """The changes on the upkeep line with this reason, if there is one."""

    return next((changes for name, changes in lines if name == reason), None)


# Debt


def test_no_debt_no_toll(character: Character) -> None:
    assert engine.debt_upkeep(character, 0) == []
    assert engine.debt_upkeep(character, 50) == []


def test_small_debt_is_a_small_toll(character: Character) -> None:
    character["income"] = 10

    for owed in (1, engine.SMALL_DEBT_LIMIT):
        lines = engine.debt_upkeep(character, -owed)
        assert lines == [("A little in debt", dict(engine.SMALL_DEBT_TOLL_PER_DAY))]


def test_deeper_debt_is_the_full_toll(character: Character) -> None:
    character["income"] = 10
    lines = engine.debt_upkeep(character, -(engine.SMALL_DEBT_LIMIT + 1))
    assert lines == [("In debt", dict(engine.DEEP_DEBT_TOLL_PER_DAY))]


def test_deep_debt_weighs_more_than_small_debt() -> None:
    assert engine.DEEP_DEBT_TOLL_PER_DAY["stress"] > engine.SMALL_DEBT_TOLL_PER_DAY["stress"]


def test_debt_stops_adding_stress_at_the_cap(character: Character) -> None:
    character["stress"] = engine.DEBT_STRESS_CAP - 1
    below = toll(engine.debt_upkeep(character, -500), "In debt")
    assert below is not None and below["stress"] > 0

    for stress in (engine.DEBT_STRESS_CAP, 100):
        character["stress"] = stress

        for owed in (1, 500):
            for _, changes in engine.debt_upkeep(character, -owed):
                assert "stress" not in changes


def test_debt_still_costs_happiness_at_the_cap(character: Character) -> None:
    character["stress"] = 100
    changes = toll(engine.debt_upkeep(character, -500), "In debt")
    assert changes == {"happiness": engine.DEEP_DEBT_TOLL_PER_DAY["happiness"]}


def test_parents_help_a_broke_character_at_home(character: Character) -> None:
    character["living"] = "parents"
    lines = engine.debt_upkeep(character, -500)

    assert toll(lines, "Parents help out") == {"money": engine.PARENTS_HELP_PER_DAY}
    assert toll(lines, "In debt") is not None


def test_parents_never_pay_past_zero(character: Character) -> None:
    character["living"] = "parents"

    for owed in range(1, engine.PARENTS_HELP_PER_DAY + 1):
        lines = engine.debt_upkeep(character, -owed)
        assert lines == [("Parents help out", {"money": owed})]


def test_housing_benefit_pays_the_rent_of_a_jobless_debtor(character: Character) -> None:
    for living in ("shared", "own_place"):
        character["living"] = living
        rent = engine.living_cost(character)
        lines = engine.debt_upkeep(character, -500)
        assert toll(lines, "Housing benefit") == {"money": rent}
        assert toll(lines, "In debt") is not None


def test_housing_benefit_never_pays_past_zero(character: Character) -> None:
    assert engine.debt_upkeep(character, -2) == [("Housing benefit", {"money": 2})]


def test_no_housing_benefit_with_a_job(character: Character) -> None:
    character["income"] = 10
    assert toll(engine.debt_upkeep(character, -500), "Housing benefit") is None


def test_items_stop_costing_deep_in_debt(character: Character) -> None:
    character["flags"] = ["item_car", "item_season_ticket", "item_gaming_pc"]
    character["money"] = engine.MONEY_TO_STOP_PAYING_ITEMS
    paid = [name for name, _ in engine.item_upkeep(character)]
    assert len(paid) == 3

    character["money"] = engine.MONEY_TO_STOP_PAYING_ITEMS - 1
    unpaid = dict(engine.item_upkeep(character))
    assert unpaid == {"Gaming PC": {"social": -1}}


def test_parents_help_can_ease_deep_debt_to_small(character: Character) -> None:
    character["living"] = "parents"
    owed = engine.SMALL_DEBT_LIMIT + engine.PARENTS_HELP_PER_DAY
    lines = engine.debt_upkeep(character, -owed)

    assert toll(lines, "A little in debt") is not None
    assert toll(lines, "In debt") is None


def test_parents_do_not_help_with_a_job_or_away_from_home(character: Character) -> None:
    character["living"] = "parents"
    character["income"] = 10
    assert toll(engine.debt_upkeep(character, -100), "Parents help out") is None

    character["living"] = "shared"
    character["income"] = 0
    assert toll(engine.debt_upkeep(character, -100), "Parents help out") is None


# Wages and stats settling back


def test_no_job_no_clever_bonus(character: Character) -> None:
    character["intelligence"] = 100
    assert engine.smart_work_bonus(character) == 0


def test_brains_pay_only_past_the_threshold(character: Character) -> None:
    character["income"] = 100

    character["intelligence"] = 50 + engine.INTELLIGENCE_GAP_TO_CHANGE_WAGES - 1
    assert engine.smart_work_bonus(character) == 0

    character["intelligence"] = 50 + engine.INTELLIGENCE_GAP_TO_CHANGE_WAGES + 15
    assert engine.smart_work_bonus(character) > 0

    character["intelligence"] = 50 - engine.INTELLIGENCE_GAP_TO_CHANGE_WAGES - 15
    assert engine.smart_work_bonus(character) < 0


def test_drift_pulls_towards_normal_without_overshooting() -> None:
    for value in (0, 20, 49, 51, 80, 100):
        change = engine.drift_change(value, 50, 0.5)
        assert abs(change) <= abs(50 - value)
        assert change == 0 or (change > 0) == (value < 50)

    assert engine.drift_change(50, 50, 0.5) == 0


def test_drift_is_gentle_close_to_normal() -> None:
    far = engine.drift_change(50 - engine.DISTANCE_TO_DRIFT_AT_FULL_RATE * 2, 50, 0.5)
    near = engine.drift_change(50 - engine.DISTANCE_TO_DRIFT_AT_FULL_RATE // 5, 50, 0.5)
    assert far > near >= 0


def test_owing_money_shows_in_the_daily_upkeep(character: Character) -> None:
    character["money"] = -200
    reasons = [reason for reason, _ in engine.daily_upkeep(character)]
    assert "In debt" in reasons


# Old age


def test_no_old_age_deaths_when_young_or_ageless() -> None:
    assert engine.old_age_death_chance(engine.AGE_TO_RISK_OLD_AGE_DEATH - 1) == 0
    assert engine.old_age_death_chance(engine.AGE_TO_RISK_OLD_AGE_DEATH + 10, "vampire") == 0


def test_old_age_gets_likelier_every_year() -> None:
    chances = [
        engine.old_age_death_chance(age) for age in range(engine.AGE_TO_RISK_OLD_AGE_DEATH, 95)
    ]

    assert chances[0] > 0
    assert chances == sorted(chances)
    assert all(chance < 1 for chance in chances)


# The creepy man in the bunny suit (a cast member) taunts a depressed character.


def _depressed_good_day(character: Character) -> None:
    character.update(
        flags=["depressed"], gloom=6, happiness=engine.HAPPINESS_FOR_GOOD_DAY, stress=0
    )


def _meet_the_bunny_man() -> None:
    engine.apply_cast_changes({engine.BUNNY: "+0"})


def test_good_days_lift_less_gloom_with_the_bunny_man(character: Character) -> None:
    _depressed_good_day(character)
    without = engine.next_gloom(character)

    _meet_the_bunny_man()
    with_him = engine.next_gloom(character)

    assert without == 6 - engine.GLOOM_LIFTED_ON_GOOD_DAY
    assert with_him == without + engine.BUNNY_RELIEF_CUT


def test_the_bunny_man_stops_taunting_once_gone(character: Character) -> None:
    _depressed_good_day(character)
    _meet_the_bunny_man()
    engine.apply_cast_changes({engine.BUNNY: "gone"})

    assert engine.next_gloom(character) == 6 - engine.GLOOM_LIFTED_ON_GOOD_DAY


def test_the_bunny_man_makes_the_way_out_harder(character: Character) -> None:
    character["flags"] = ["depressed"]
    way_out: engine.Option = {"category": "depression"}  # type: ignore[typeddict-item]

    assert engine.depression_modifiers(way_out, character) == []

    _meet_the_bunny_man()
    amounts = [amount for _, amount in engine.depression_modifiers(way_out, character)]

    assert amounts == [-engine.BUNNY_TAUNT_PENALTY]


def test_the_bunny_man_only_taunts_when_depressed(character: Character) -> None:
    _meet_the_bunny_man()
    way_out: engine.Option = {"category": "depression"}  # type: ignore[typeddict-item]

    assert engine.depression_modifiers(way_out, character) == []
