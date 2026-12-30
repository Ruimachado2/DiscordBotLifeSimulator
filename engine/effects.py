"""
Card effects: turning sizes like "+M" into numbers, applying "sets"
and flags, traits, costs and the character's maximum health.
"""

from collections.abc import Iterable

import database

from .conditional_stats import stat_counts
from .data.cast import OLD_HOME_FLAGS
from .data.constants import (
    DIFFICULTY,
    EFFECT_SIZES,
    HOUSING,
    JOB_FLAG,
    LOWEST_MAX_HEALTH,
    MAX_HEALTH_LOST_PER_INJURY,
    MONEY_SIZES,
    OFFER_SHARE_PER_ACADEMICS_POINT,
    STAT_GAP_TO_CHANGE_WAGES,
)
from .data.forms import FORMS
from .data.home import HOME_OWNER_FLAG, MORTGAGE_PER_DAY
from .data.moodlets import MOODLETS
from .data.mutations import MUTATIONS
from .data.places import HOME, PLACES
from .data.tokens import SPELLS
from .data.traits import TRAITS
from .helpers import stat_value
from .personality import change_personality
from .stages import stage_of
from .types import Changes, Character, Effects, Option, Sets, Trait


def exact_target(value: str, current: int) -> int:
    """
    Where an "=N" effect leaves the stat: N. "=80:100" is a two-step
    version: 80 if the stat is below 80, otherwise 100.
    """

    low, _, high = value[1:].partition(":")

    if high and current >= int(low):
        return int(high)

    return int(low)


def effect_amount(stat: str, value: str | int, character: Character) -> int:
    """
    One card effect as a change: "+M" or "-S" (a size), a plain number
    (exactly that much), "=100" (whatever it takes to reach 100) or
    "=80:100" (reach 80 if below it, else 100).
    """

    if not isinstance(value, str):
        return int(value)

    if value.startswith("="):
        return exact_target(value, stat_value(character, stat)) - stat_value(character, stat)

    sign = -1 if value.startswith("-") else 1
    size = value.lstrip("+-")

    if stat == "money":
        return sign * round(MONEY_SIZES[size] * stage_of(character["age"]).money_scale)

    return sign * EFFECT_SIZES[size]


def resolve_effects(effects: Effects | None, character: Character) -> Changes:
    """A card's effects dict with every size turned into a number."""

    return {
        stat: effect_amount(stat, value, character)
        for stat, value in (effects or {}).items()
        if stat_counts(stat, character)
    }


def apply_flag_changes(flags: Iterable[str], changes: Iterable[str]) -> list[str]:
    """
    The character's flags after changes like ["famous", "-has_cat"]
    (a name adds the flag, "-name" removes it).
    """

    result = set(flags)

    for change in changes:
        if change.startswith("-"):
            result.discard(change[1:])
        else:
            result.add(change)

    return sorted(result)


def income_offer(income: int, character: Character) -> int:
    """A new job's pay, better for the well qualified and worse for the rest."""

    away = character["academics"] - 50

    if abs(away) < STAT_GAP_TO_CHANGE_WAGES:
        return income

    return max(1, round(income * (1 + away * OFFER_SHARE_PER_ACADEMICS_POINT)))


def resolve_sets(sets: Sets | None, character: Character) -> Sets:
    """
    Turn an option's "sets" into final values. A string like "+5" or
    "-3" changes the current value instead (e.g. a raise in income).
    Flag and cast changes are left as they are (see apply_flag_changes
    and cast.apply_cast_changes).
    """

    final: Sets = {}

    for field, value in (sets or {}).items():
        if field == "flags":
            final[field] = list(value)
            continue

        if field == "cast":
            final[field] = dict(value)
            continue

        if field == "personality":
            final[field] = change_personality(character, value)
            continue

        if field == "rep":
            # Faction standing changes, kept as they are (factions.py).
            final[field] = dict(value)
            continue

        if field == "experiences":
            # Life experiences gained or lost, kept as they are
            # (experiences.py).
            final[field] = list(value)
            continue

        if isinstance(value, str) and value[:1] in "+-":
            value = max(0, stat_value(character, field) + int(value))

        if field == "income" and isinstance(value, int) and value > 0:
            value = income_offer(value, character)

        final[field] = value

    # No wage, no job: whatever took the pay away took the job with it.
    if final.get("income") == 0:
        final["flags"] = [*final.get("flags", []), f"-{JOB_FLAG}"]

    # A new home has new neighbours and a new landlord (unless this very
    # result is what brings one of them along).
    if final.get("living", character["living"]) != character["living"]:
        flags = final.get("flags", [])
        old = [f"-{flag}" for flag in OLD_HOME_FLAGS if flag not in flags]
        final["flags"] = [*flags, *old]

    return final


def traits_of(character: Character) -> list[tuple[str, Trait]]:
    """
    The character's traits as (flag, trait) pairs, mutations included,
    with the moods they are in (moodlets work like traits while they
    last), the players' blessings and curses (data/tokens.py), and the
    place they are in when it isn't home (data/places.py), as
    "place_<id>".
    """

    traits: list[tuple[str, Trait]] = [
        (f, TRAITS.get(f) or MUTATIONS.get(f) or MOODLETS.get(f) or SPELLS[f])
        for f in character.get("flags", [])
        if f in TRAITS or f in MUTATIONS or f in MOODLETS or f in SPELLS
    ]
    place = character.get("place", HOME)

    if place != HOME:
        traits.append((f"place_{place}", PLACES[place]))

    return traits


def difficulty_of(option: Option) -> tuple[str, int, float]:
    return DIFFICULTY[option.get("difficulty", "normal")]


def change_flags(*changes: str) -> None:
    """Give the character these flags, and take away the ones with a minus in front."""

    flags = database.get_character()["flags"]
    database.set_character(flags=apply_flag_changes(flags, list(changes)))


def money_cost(option: Option, character: Character) -> int:
    """The money an option costs up front (0 if it's free)."""

    money = option["effects"].get("money", 0)

    return max(0, -effect_amount("money", money, character))


def living_cost(character: Character) -> int:
    if HOME_OWNER_FLAG in character["flags"]:
        return MORTGAGE_PER_DAY

    return HOUSING.get(character["living"], ("", 0))[1]


def max_health(age: int, form: str = "human", injuries: int = 0) -> int:
    """
    The most health the character can have: it slowly drops after 50
    (not if ageless), and every injury takes MAX_HEALTH_LOST_PER_INJURY off.
    """

    top = 100 if FORMS[form].get("ageless") else max(30, min(100, 100 - int((age - 50) * 1.5)))

    return max(LOWEST_MAX_HEALTH, top - MAX_HEALTH_LOST_PER_INJURY * injuries)
