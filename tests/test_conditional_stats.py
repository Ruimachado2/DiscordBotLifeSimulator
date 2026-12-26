"""
Stats that only apply some of the time (engine/conditional_stats.py):
academics at school or college, job performance with a job.
"""

import engine
from engine.types import Character


def test_teens_are_in_education_even_with_a_job(character: Character) -> None:
    character["age"] = 16
    character["income"], character["flags"] = 0, []
    assert engine.stat_is_active("academics", character)
    character["income"], character["flags"] = 10, ["has_job"]
    assert engine.stat_is_active("academics", character)


def test_young_adults_study_until_they_get_a_job(character: Character) -> None:
    character["age"] = 20
    character["income"], character["flags"] = 0, []
    assert engine.stat_is_active("academics", character)
    character["income"], character["flags"] = 10, ["has_job"]
    assert not engine.stat_is_active("academics", character)


def test_adults_have_no_academics(character: Character) -> None:
    character["age"] = 40
    assert not engine.stat_is_active("academics", character)


def test_job_performance_needs_a_job(character: Character) -> None:
    character["income"], character["flags"] = 0, []
    assert not engine.stat_is_active("job_performance", character)
    character["income"], character["flags"] = 10, ["has_job"]
    assert engine.stat_is_active("job_performance", character)


def test_job_performance_effects_and_checks_need_a_job(character: Character) -> None:
    character["income"], character["flags"] = 0, []
    character["job_performance"] = 100
    changes = engine.resolve_effects({"job_performance": "+M", "happiness": "+S"}, character)
    assert changes == {"happiness": engine.EFFECT_SIZES["S"]}
    option = {"checks": {"job_performance": 1}}
    assert engine.roll_modifiers(option, character) == []  # type: ignore[arg-type]


def test_academics_still_count_after_school(character: Character) -> None:
    character["age"] = 40
    character["academics"] = 90
    changes = engine.resolve_effects({"academics": "+M"}, character)
    assert changes == {"academics": engine.EFFECT_SIZES["M"]}
    option = {"checks": {"academics": 1}}
    assert engine.roll_modifiers(option, character) != []  # type: ignore[arg-type]


def test_academics_are_shown_after_school_only_once_changed(character: Character) -> None:
    character["age"] = 40
    character["academics"] = engine.STAT_ON_ARRIVAL_VALUE
    assert "academics" not in engine.shown_stats(character, engine.BOUNDED_STATS)
    character["academics"] = 70
    assert "academics" in engine.shown_stats(character, engine.BOUNDED_STATS)


def test_academics_do_not_drift_after_school(character: Character) -> None:
    character["age"] = 40
    character["academics"] = 90
    lines = engine.daily_upkeep(character)
    settled = next((changes for reason, changes in lines if "settle" in reason), {})
    assert "academics" not in settled


def test_job_performance_resets_without_a_job(character: Character) -> None:
    character["income"], character["flags"] = 0, []
    character["job_performance"] = 90
    lines = engine.daily_upkeep(character)
    settled = next(changes for reason, changes in lines if "settle" in reason)
    assert settled["job_performance"] == engine.STAT_ON_ARRIVAL_VALUE - 90


# Pay and job offers


def test_academics_and_job_performance_change_wages(character: Character) -> None:
    character["income"], character["flags"] = 20, ["has_job"]
    gap = engine.STAT_GAP_TO_CHANGE_WAGES
    assert engine.stat_wage_bonus(character, "academics") == 0
    character["academics"] = 50 + gap + 15
    character["job_performance"] = 50 - gap - 15
    assert engine.stat_wage_bonus(character, "academics") > 0
    assert engine.stat_wage_bonus(character, "job_performance") < 0
    character["income"], character["flags"] = 0, []
    assert engine.stat_wage_bonus(character, "academics") == 0


def test_better_academics_mean_better_job_offers(character: Character) -> None:
    assert engine.resolve_sets({"income": 10}, character) == {"income": 10}
    character["academics"] = 90
    assert engine.resolve_sets({"income": 10}, character)["income"] > 10
    character["academics"] = 10
    assert engine.resolve_sets({"income": 10}, character)["income"] < 10
    assert engine.resolve_sets({"income": 0}, character) == {"income": 0, "flags": ["-has_job"]}
