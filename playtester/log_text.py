"""
Small text helpers for the logs: signed numbers, stat changes,
where the character lives, percentages.
"""

import engine


SHORT = {
    "happiness": "Happiness",
    "health": "Health",
    "intelligence": "Intelligence",
    "social": "Social",
    "stress": "Stress",
    "money": "Money",
}


def signed(n):
    return engine.format_modifier(n)


def changes_text(changes):
    return ", ".join(
        f"{SHORT.get(stat, stat)} {signed(amount)}"
        for stat, amount in changes.items()
    ) or "nothing"


def stats_line(before, after):
    """Health 80 (-5) · Money 31 (+6) ... changed values get a (+n)."""

    parts = []

    for stat in engine.BOUNDED_STATS + ("money",):
        value = after[stat]
        delta = after[stat] - before[stat]
        parts.append(
            f"{SHORT[stat]} {value} ({signed(delta)})" if delta
            else f"{SHORT[stat]} {value}"
        )

    return " · ".join(parts)


def living_text(character):
    living, rent = engine.LIVING.get(character["living"], ("?", 0))
    family = engine.family_text(character)
    form = engine.form_of(character)
    creature = (f"{form['emoji']} {form['name']}, "
                if character["form"] != "human" else "")
    return (f"{creature}{living}, income {character['income']}/day, "
            f"rent {rent}/day" + (f", {family}" if family else ""))


def percent(part, whole):
    return f"{part / whole * 100:.0f}%" if whole else "-"
