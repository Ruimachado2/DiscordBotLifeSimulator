"""
Small text helpers for the logs: signed numbers, stat changes,
where the character lives, percentages.
"""

import engine
from engine.types import Changes, Character

SHORT = {
    "happiness": "Happiness",
    "health": "Health",
    "fitness": "Fitness",
    "intelligence": "Intelligence",
    "academics": "Academics",
    "job_performance": "Job performance",
    "social": "Social",
    "stress": "Stress",
    "money": "Money",
}


def signed(n: int) -> str:
    return engine.format_modifier(n)


def changes_text(changes: Changes) -> str:
    return (
        ", ".join(f"{SHORT.get(stat, stat)} {signed(amount)}" for stat, amount in changes.items())
        or "nothing"
    )


def stats_line(before: Character, after: Character) -> str:
    """Health 80 (-5) · Money 31 (+6) ... changed values get a (+n)."""

    parts = []

    for stat in (*engine.shown_stats(after, engine.BOUNDED_STATS), "money"):
        value = engine.stat_value(after, stat)
        delta = value - engine.stat_value(before, stat)
        parts.append(
            f"{SHORT[stat]} {value} ({signed(delta)})" if delta else f"{SHORT[stat]} {value}"
        )

    return " · ".join(parts)


def living_text(character: Character) -> str:
    living, rent = engine.HOUSING.get(character["living"], ("?", 0))
    family = engine.family_text(character)
    form = engine.form_of(character)
    creature = f"{form['emoji']} {form['name']}, " if character["form"] != "human" else ""
    return f"{creature}{living}, income {character['income']}/day, rent {rent}/day" + (
        f", {family}" if family else ""
    )


def percent(part: float, whole: float) -> str:
    return f"{part / whole * 100:.0f}%" if whole else "-"
