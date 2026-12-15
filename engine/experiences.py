"""
Life experiences: a plain record of things that have happened to the
character and stay true for the rest of the life, such as learning to
drive (list in data/experiences.py). They never touch rolls, stats or
draws: cards only read them to offer or lock options.

Cards give one in their sets, {"experiences": ["driving"]} (or take it
away with "-driving"), and need one in their conditions,
{"experiences": ["driving"]} or {"experiences": ["-driving"]}.
"""

from typing import Any

import database

from .data.experiences import EXPERIENCES


def experiences_of() -> dict[str, int]:
    """The character's life experiences as {id: day it happened}."""

    return database.get_experiences()


def experience_problems(rule: list[str]) -> list[str]:
    """Why an "experiences" condition isn't met (empty if it is)."""

    have = experiences_of()
    reasons = []

    for wanted in rule:
        if wanted.startswith("-") and wanted[1:] in have:
            reasons.append(f"has experience {wanted[1:]}")
        elif not wanted.startswith("-") and wanted not in have:
            reasons.append(f"needs experience {wanted}")

    return reasons


def apply_experience_changes(changes: list[str], day: int) -> list[str]:
    """
    Record experiences gained ("driving") and drop those lost
    ("-driving"). Returns only the changes that changed something.
    """

    have = experiences_of()
    done = []

    for change in changes:
        name = change.lstrip("-")

        if change.startswith("-") and name in have:
            database.drop_experience(name)
            del have[name]
            done.append(change)
        elif not change.startswith("-") and name not in have:
            database.add_experience(name, day)
            have[name] = day
            done.append(change)

    return done


def experience_change_text(change: str) -> str:
    """A line for the day's results: "🚗 Learned to drive"."""

    experience = EXPERIENCES[change.lstrip("-")]
    line = experience["lost"] if change.startswith("-") else experience["gained"]
    return f"{experience['emoji']} {line}"


def experiences_text() -> str:
    """The character sheet's line: "🚗 Can drive • ..." (empty with none)."""

    have = experiences_of()
    return " • ".join(
        f"{EXPERIENCES[key]['emoji']} {EXPERIENCES[key]['name']}"
        for key in sorted(have, key=have.__getitem__)
        if key in EXPERIENCES
    )


def experience_rule_problems(where: str, rule: Any) -> list[str]:
    """Mistakes in a card's "experiences" list (in sets or conditions)."""

    if not isinstance(rule, list) or not all(isinstance(item, str) for item in rule):
        return [f'{where}: experiences must be a list like ["driving", "-swimming"]']

    return [
        f"{where}: unknown experience '{item}' (use {', '.join(EXPERIENCES)})"
        for item in rule
        if item.lstrip("-") not in EXPERIENCES
    ]
