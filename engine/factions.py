"""
Factions and reputation (data/factions.py): how the character stands
with the vampires, the frogs, the council, the neighbours, the gym chads, the
appliances and the cult, and how card outcomes change it.
"""

from functools import cache
from typing import cast

import database

from .data.constants import CRITICAL_FAILURE, CRITICAL_SUCCESS, MILD_FAILURE, MILD_SUCCESS
from .data.emojis import EMOJI
from .data.factions import FACTIONS, REP_MAX, REP_MIN, REP_WORDS
from .types import Event, RollResult


def reputation() -> dict[str, int]:
    """The character's standing with every faction (0 if never met)."""

    saved = database.get_reputation()
    return {key: saved.get(key, 0) for key in FACTIONS}


def faction_of(event: Event) -> str | None:
    """The faction a card's outcome counts for, if any."""

    if "faction" in event:
        return event["faction"]

    return _faction_of_category(event.get("category", ""))


@cache
def _faction_of_category(category: str) -> str | None:
    return next((key for key, f in FACTIONS.items() if category in f["categories"]), None)


def is_core(faction: str) -> bool:
    """One of the factions every life keeps running into."""

    return "draw_share" in FACTIONS[faction]


def outcome_rep(level: int, core: bool = False) -> int:
    """
    How much a card's outcome moves its faction's standing. Core factions
    come up so often that a mild result leaves it alone.
    """

    if core and MILD_FAILURE <= level <= MILD_SUCCESS:
        return 0

    if level >= CRITICAL_SUCCESS:
        return 2
    if level >= MILD_SUCCESS:
        return 1
    if level <= CRITICAL_FAILURE:
        return -2
    return -1


def rep_changes(
    event: Event, result: RollResult, event_rep: dict[str, str] | None = None
) -> dict[str, int]:
    """
    How the day's card changes standing: its faction by the outcome,
    plus the option's own "rep" sets and the event's (event_rep).
    """

    changes: dict[str, int] = {}
    faction = faction_of(event)

    if faction:
        changes[faction] = outcome_rep(result["level"], is_core(faction))

    for key, value in [*result["rep_changes"].items(), *(event_rep or {}).items()]:
        changes[key] = changes.get(key, 0) + int(value)

    return {key: amount for key, amount in changes.items() if amount}


def apply_rep_changes(changes: dict[str, int]) -> list[tuple[str, int, int]]:
    """Save standing changes, and return them as (faction, before, after)."""

    current = reputation()
    done = []

    for key, amount in changes.items():
        standing_after = max(REP_MIN, min(REP_MAX, current[key] + amount))

        if standing_after != current[key]:
            database.set_reputation(key, standing_after)
            done.append((key, current[key], standing_after))

    return done


def rep_word(standing: int) -> str:
    """What a standing is called ("Liked", "Sworn enemy"...)."""

    return next(word for limit, word in REP_WORDS if standing <= limit)


def rep_change_text(changes: list[tuple[str, int, int]]) -> list[str]:
    """Standing changes as lines for players."""

    lines = []

    for key, standing_before, standing_after in changes:
        faction = FACTIONS[key]
        arrow = EMOJI.STANDING_UP if standing_after > standing_before else EMOJI.STANDING_DOWN
        lines.append(
            f"{arrow} {faction['emoji']} {faction['name']}: {standing_after:+d} ({rep_word(standing_after)})"
        )

    return lines


def reputation_text() -> str:
    """The factions the character is known to, in one line."""

    known = [(key, value) for key, value in reputation().items() if value]
    return " • ".join(
        f"{FACTIONS[key]['emoji']} {FACTIONS[key]['name'].removeprefix('The ')}: "
        f"{rep_word(value)} ({value:+d})"
        for key, value in sorted(known, key=lambda item: -abs(item[1]))
    )


def rep_condition_problems(rule: object) -> list[str]:
    """Mistakes in a card's {"rep": {...}} condition."""

    if not isinstance(rule, dict):
        return ["rep condition must be {faction: {min/max}}"]

    problems = []

    for key, limits in cast(dict[str, object], rule).items():
        if key not in FACTIONS:
            problems.append(f"unknown faction '{key}'")
        elif not isinstance(limits, dict) or not set(limits) <= {"min", "max"}:
            problems.append(f"rep condition for {key} must be {{min/max}}")

    return problems
