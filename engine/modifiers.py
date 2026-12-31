"""
Roll modifiers: how the character's stats, traits and the option's
checks add to the D20, and the success chance shown on polls.
"""

from collections.abc import Iterable

import database

from .cast import opinion_modifiers
from .conditional_stats import stat_counts
from .conduct import conduct_modifiers
from .crossovers import crossover_modifiers
from .data.constants import (
    CRITICAL_FAILURE,
    DONE_BEFORE_BONUS,
    FITNESS_ROLL_BONUS,
    FITNESS_TO_BE_FIT,
    FITNESS_TO_BE_UNFIT,
    LEARNT_FROM_FAILURE_BONUS,
    MAX_MODIFIER,
    MILD_SUCCESS,
    OUTCOME_NAMES,
    REASONS_SHOWN,
    TOTAL_TO_GET_MILD_SUCCESS,
    WILD_MARK,
)
from .depression import depression_modifiers, is_depressed
from .effects import difficulty_of, traits_of
from .growth import momentum_modifiers
from .hedge_war import war_modifiers
from .helpers import stat_value
from .partner import compatibility_modifiers, juggling_modifiers
from .personality import personality_modifiers
from .song_contest import jury_modifiers
from .stages import form_of
from .types import Character, Modifier, Option, StatChecks


def money_score(money: int) -> int:
    """Money's effect on a roll: being broke hurts, being rich helps."""

    if money < 0:
        return -3
    if money < 20:
        return -2
    if money < 50:
        return -1
    if money < 150:
        return 0
    if money < 300:
        return 1
    if money < 600:
        return 2
    return 3


def stat_score(stat: str, value: int) -> float:
    if stat == "money":
        return money_score(value)

    # Every 15 points away from 50 is worth 1 (so -3 to +3).
    return (value - 50) / 15


def roll_modifiers(option: Option, character: Character) -> list[Modifier]:
    """
    The bonuses and penalties added to the D20 for this option,
    as a list of (reason, amount).
    """

    modifiers: list[Modifier] = []

    # Stats relevant to this option, averaged.
    stat_checks: StatChecks = {
        stat: direction
        for stat, direction in option.get("checks", {}).items()
        if stat_counts(stat, character)
    }

    if stat_checks:
        total = sum(
            stat_score(stat, stat_value(character, stat)) * direction
            for stat, direction in stat_checks.items()
        )
        skill = round(total / len(stat_checks))

        if skill:
            names = ", ".join(stat.capitalize() for stat in stat_checks)
            modifiers.append((names, skill))

    # The character's form (werewolves are strong, vampires charming...).
    form = form_of(character)
    form_bonus = sum(
        amount for stat, amount in form.get("checks", {}).items() if stat in stat_checks
    )

    if form_bonus:
        modifiers.append((form["name"], form_bonus))

    # Traits that help with the stats being checked.
    for _, trait in traits_of(character):
        bonus = sum(
            amount for stat, amount in trait.get("checks", {}).items() if stat in stat_checks
        )

        if bonus:
            modifiers.append((trait["name"], bonus))

    # Personality: scales whose stats the option checks, and daring or
    # caution on hard and easy options.
    modifiers += personality_modifiers(option, character, option.get("difficulty", "normal"))

    # Streaks, and how well the couple gets on (relationship events).
    modifiers += momentum_modifiers(character)
    modifiers += compatibility_modifiers(option, character)

    # The cast a card features: a fan helps, a grudge gets in the way.
    modifiers += opinion_modifiers(option, character)
    # More than one partner makes romance harder (uncapped).
    modifiers += juggling_modifiers(option, character)
    # Two systems meeting: a werewolf with the pets, precognition and the rival...
    modifiers += crossover_modifiers(option, character)

    # The song contest's final: every faction's jury has had its say.
    modifiers += jury_modifiers(option)
    # The bin war: weapons in battle, and the war record at the summit.
    modifiers += war_modifiers(option, character)

    # Doing what they're known for, or the opposite.
    modifiers += conduct_modifiers(option, character)
    # The same choice again: learnt from last time.
    modifiers += practice_modifiers(option)

    # Fitness helps anything physical (options that check health).
    if "health" in stat_checks and "fitness" not in stat_checks:
        if character["fitness"] >= FITNESS_TO_BE_FIT:
            modifiers.append(("In great shape", FITNESS_ROLL_BONUS))
        elif character["fitness"] <= FITNESS_TO_BE_UNFIT:
            modifiers.append(("Out of shape", -FITNESS_ROLL_BONUS))

    # General state that affects everything you do.
    if character["stress"] >= 80:
        modifiers.append(("Overwhelmed by stress", -2))

    if character["health"] <= 25:
        modifiers.append(("Poor health", -2))

    # Depression weighs on everything (and already covers feeling low).
    modifiers += depression_modifiers(option, character)

    if character["happiness"] <= 20 and not is_depressed(character):
        modifiers.append(("Feeling low", -1))
    elif character["happiness"] >= 80:
        modifiers.append(("In high spirits", 1))

    return modifiers


def practice_modifiers(option: Option) -> list[Modifier]:
    """The character has made this very choice before in this life, and learnt from it."""

    last = database.last_outcome(option.get("event_id"), option.get("key"))

    if last is None:
        return []

    if last in (OUTCOME_NAMES[level] for level in range(CRITICAL_FAILURE, MILD_SUCCESS)):
        return [("Learnt from last time", LEARNT_FROM_FAILURE_BONUS)]

    return [("Has done this before", DONE_BEFORE_BONUS)]


def total_modifier(modifiers: Iterable[Modifier]) -> int:
    """
    The modifiers added up and kept within MAX_MODIFIER, except wild ones
    (their reason starts with WILD_MARK), which are added after the cap.
    """

    wild = sum(amount for reason, amount in modifiers if reason.startswith(WILD_MARK))
    total = sum(amount for _, amount in modifiers) - wild

    return max(-MAX_MODIFIER, min(MAX_MODIFIER, total)) + wild


def option_modifier(option: Option, character: Character, extra: Iterable[Modifier] = ()) -> int:
    """
    Everything added to the D20 for this option: the character's state
    and any extra modifiers such as an omen (capped at MAX_MODIFIER),
    plus the option's difficulty.
    """

    state = total_modifier(roll_modifiers(option, character) + list(extra))

    return state + difficulty_of(option)[1]


def main_reasons(option: Option, character: Character) -> str:
    """The one or two things that sway this roll most, for the poll ("" if nothing does)."""

    reasons = sorted(roll_modifiers(option, character), key=lambda reason: -abs(reason[1]))

    return ", ".join(f"{reason} {amount:+d}" for reason, amount in reasons[:REASONS_SHOWN])


def success_chance(modifier: int) -> int:
    """
    The chance (in %) that a roll with this modifier is at least a mixed
    success: a natural 20 always is, a natural 1 never, and otherwise the
    roll plus the modifier must reach TOTAL_TO_GET_MILD_SUCCESS.
    """

    wins = 1 + sum(1 for roll in range(2, 20) if roll + modifier >= TOTAL_TO_GET_MILD_SUCCESS)
    return wins * 5
