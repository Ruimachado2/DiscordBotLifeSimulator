"""
The partner's personality: rolled when the character starts dating,
forgotten when they're single again, and how well the two get along.
"""

import database

from .data.personality import (
    COMPATIBILITY,
    COMPATIBILITY_CATEGORIES,
    COMPATIBILITY_MAX,
)
from .names import names_of
from .personality import personality_of, read_scores, roll_personality, trait_label
from .types import Character, Modifier, Option, Scores, Upkeep


def partner_personality_of(character: Character) -> Scores:
    """The partner's scores, {scale: score} (empty when single)."""

    if character["partner"] == "single":
        return {}

    return read_scores(character.get("partner_personality"))


def sync_partner() -> None:
    """Give a new partner a personality; forget it when single."""

    character = database.get_character()
    stored = character.get("partner_personality") or "{}"

    if character["partner"] == "single":
        if stored != "{}":
            database.set_character(partner_personality="{}")
    elif stored == "{}":
        database.set_character(partner_personality=roll_personality())


def compatibility(character: Character) -> int:
    """How well the character and their partner get on, -3..3."""

    mine = personality_of(character)
    theirs = partner_personality_of(character)
    score = sum(
        (1 if (mine[scale] > 0) == (theirs[scale] > 0) else -1) for scale in mine if scale in theirs
    )

    return max(-COMPATIBILITY_MAX, min(COMPATIBILITY_MAX, score))


def compatibility_label(character: Character) -> str:
    return COMPATIBILITY[compatibility(character)][0]


def compatibility_upkeep(character: Character) -> list[Upkeep]:
    """The relationship's daily mood: [(reason, effects)] (maybe empty)."""

    if character["partner"] == "single":
        return []

    label, effects, _ = COMPATIBILITY[compatibility(character)]

    return [(f"Relationship: {label.lower()}", dict(effects))] if effects else []


def compatibility_modifiers(option: Option, character: Character) -> list[Modifier]:
    """[(reason, amount)] on relationship and family events."""

    if character["partner"] == "single" or option.get("category") not in COMPATIBILITY_CATEGORIES:
        return []

    label, _, bonus = COMPATIBILITY[compatibility(character)]

    return [(label, bonus)] if bonus else []


def partner_text(character: Character) -> str:
    """e.g. "Indie: Very daring, Thrifty · Great match" (empty if single)."""

    if character["partner"] == "single":
        return ""

    theirs = partner_personality_of(character)
    traits = ", ".join(trait_label(s, v) for s, v in theirs.items()) or "Perfectly balanced"
    name = names_of(character).get("partner") or "Your partner"

    return f"{name}: {traits} · {compatibility_label(character)}"
