"""
The partner's personality: rolled when the character starts dating,
forgotten when they're single again, and how well the two get along.
Also extra partners (lovers): affairs, open relationships, and how
juggling them makes romance harder.
"""

import database

from .data.constants import (
    AFFAIR_STRESS_PER_DAY,
    AFFAIR_STRESS_PER_DAY_MAX,
    JUGGLING_CATEGORIES,
    JUGGLING_PENALTY_PER_LOVER,
    LOVER_PER_DAY,
    WILD_MARK,
)
from .data.personality import (
    COMPATIBILITY,
    COMPATIBILITY_CATEGORIES,
    COMPATIBILITY_MAX,
)
from .data.romance import LOVER_KIND_FLAGS, PARTNER_KIND_FLAGS
from .names import cast_names_of
from .personality import personality_of, read_scores, roll_personality, trait_label
from .types import Character, Modifier, Option, Scores, Upkeep


def partner_personality_of(character: Character) -> Scores:
    """The partner's scores, {scale: score} (empty when single)."""

    if character["partner"] == "single":
        return {}

    return read_scores(character.get("partner_personality"))


def sync_partner() -> None:
    """
    Give a new partner a personality; forget it when single. An open
    relationship, and the one forgiveness after an affair, end with the
    partner they belonged to.
    """

    character = database.get_character()
    stored = character.get("partner_personality") or "{}"

    if character["partner"] == "single":
        if stored != "{}":
            database.set_character(partner_personality="{}")
        flags = [f for f in character["flags"] if f not in PARTNER_FLAGS]
        if flags != character["flags"]:
            database.set_character(flags=flags)
    elif stored == "{}":
        database.set_character(partner_personality=roll_personality())

    character = database.get_character()

    if not character["lovers"]:
        flags = [f for f in character["flags"] if f not in LOVER_KIND_FLAGS]
        if flags != character["flags"]:
            database.set_character(flags=flags)


# The flag saying the main partner knows about (and agreed to) lovers.
OPEN_RELATIONSHIP = "open_relationship"

# The flag saying the main partner has already forgiven an affair once.
PARTNER_FORGAVE = "partner_forgave"

# Flags that belong to one partner: dropped when they leave.
PARTNER_FLAGS = (OPEN_RELATIONSHIP, PARTNER_FORGAVE, *PARTNER_KIND_FLAGS)


def partner_count(character: Character) -> int:
    """Everyone the character is seeing right now, main partner included."""

    return (character["partner"] != "single") + character.get("lovers", 0)


def has_affair(character: Character) -> bool:
    """Lovers kept secret from a dating or married partner."""

    return (
        character["partner"] != "single"
        and character.get("lovers", 0) > 0
        and OPEN_RELATIONSHIP not in character["flags"]
    )


def partners_added(option: Option, character: Character) -> int:
    """
    How many partners an option's success would add, all told (0 if
    none): a lover becoming the main partner adds nobody.
    """

    sets = option.get("sets") or {}
    lovers = character.get("lovers", 0)
    change = 0

    if character["partner"] == "single" and sets.get("partner") in ("dating", "married"):
        change += 1
    elif character["partner"] != "single" and sets.get("partner") == "single":
        change -= 1

    new_lovers = sets.get("lovers")

    if isinstance(new_lovers, str) and new_lovers[:1] in "+-":
        change += max(-lovers, int(new_lovers))
    elif isinstance(new_lovers, int):
        change += new_lovers - lovers

    return max(0, change)


def juggling_modifiers(option: Option, character: Character) -> list[Modifier]:
    """
    [(reason, amount)]: -JUGGLING_PENALTY_PER_LOVER for every partner beyond the
    first, on romance events and on any option that adds a partner
    (counting the one it adds). Wild, so it isn't capped.
    """

    count = partner_count(character)
    added = partners_added(option, character)

    if added:
        extra = count + added - 1
    elif option.get("category") in JUGGLING_CATEGORIES:
        extra = count - 1
    else:
        extra = 0

    if extra <= 0:
        return []

    return [(f"{WILD_MARK} Juggling {count + added} partners", -JUGGLING_PENALTY_PER_LOVER * extra)]


def lover_upkeep(character: Character) -> list[Upkeep]:
    """The daily cost and fun of lovers, and the stress of hiding them."""

    lovers = character.get("lovers", 0)

    if not lovers:
        return []

    effects = {stat: amount * lovers for stat, amount in LOVER_PER_DAY.items()}

    if has_affair(character):
        effects["stress"] = effects.get("stress", 0) + min(
            AFFAIR_STRESS_PER_DAY_MAX, AFFAIR_STRESS_PER_DAY * lovers
        )
        reason = "Keeping a secret lover" if lovers == 1 else f"Keeping {lovers} secret lovers"
    else:
        reason = "Your lover" if lovers == 1 else f"Your {lovers} lovers"

    return [(reason, effects)]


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
    name = cast_names_of(character).get("partner") or "Your partner"

    return f"{name}: {traits} · {compatibility_label(character)}"
