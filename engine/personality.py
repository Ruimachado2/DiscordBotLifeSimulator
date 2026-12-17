"""
Personality: rolling a new life's personality, describing it, and the
effects of each scale (see data/personality.py for the numbers).
"""

import json
import random
from collections.abc import Mapping
from typing import Literal

from .data.personality import (
    PERSONALITY,
    SCORE_CHANCES,
    SCORE_MAX,
    SCORE_MIN,
)
from .types import Character, Event, Modifier, Option, Scores, StatChecks

# The special effects a scale can have, per point of score (data/personality.py).
PersonalityEffect = Literal["wages", "lifestyle", "treat_joy", "lonely_below"]


def personality_of(character: Character) -> Scores:
    """The character's scores, {scale: score}, without the zeros."""

    return read_scores(character.get("personality"))


def read_scores(raw: str | Mapping[str, int] | None) -> Scores:
    """Scores as stored (JSON) or as a dict, without the zeros."""

    raw = raw or "{}"
    scores = json.loads(raw) if isinstance(raw, str) else dict(raw)

    return {scale: score for scale, score in scores.items() if scale in PERSONALITY and score}


def roll_personality() -> str:
    """A random personality for a new life, as stored (JSON)."""

    scores, chances = zip(*SCORE_CHANCES.items(), strict=True)

    return json.dumps({scale: random.choices(scores, chances)[0] for scale in PERSONALITY})


def change_personality(character: Character, changes: Mapping[str, str | int]) -> str:
    """
    The personality after a card's "sets", e.g. {"daring": "+1"} or
    {"daring": 2}, kept between SCORE_MIN and SCORE_MAX (as stored).
    """

    scores = personality_of(character)

    for scale, value in changes.items():
        if isinstance(value, str):
            value = scores.get(scale, 0) + int(value)
        scores[scale] = max(SCORE_MIN, min(SCORE_MAX, value))

    return json.dumps(scores)


def trait_label(scale: str, score: int) -> str:
    """e.g. "Very outgoing", "Shy" (empty for 0)."""

    info = PERSONALITY[scale]
    word = info["high"] if score > 0 else info["low"]

    if abs(score) >= 2:
        return f"Very {word[0].lower()}{word[1:]}"

    return word


def personality_traits(character: Character) -> list[tuple[str, str, str]]:
    """[(emoji, label, description)] for every scale that isn't 0."""

    traits: list[tuple[str, str, str]] = []

    for scale, score in personality_of(character).items():
        info = PERSONALITY[scale]
        description = info["high_description"] if score > 0 else info["low_description"]
        traits.append((info["emoji"], trait_label(scale, score), description))

    return traits


def personality_text(character: Character) -> str:
    """e.g. "Very outgoing, Cautious, Big spender"."""

    labels = [label for _, label, _ in personality_traits(character)]

    return ", ".join(labels) if labels else "Perfectly balanced"


def personality_amount(character: Character, effect: PersonalityEffect) -> float:
    """The total of one special effect (wages, lonely_below...)."""

    return sum(
        PERSONALITY[scale].get(effect, 0) * score
        for scale, score in personality_of(character).items()
    )


def personality_modifiers(option: Option, character: Character, difficulty: str) -> list[Modifier]:
    """
    Roll modifiers from the personality, as [(reason, amount)]: scales
    whose stats the option checks, and daring or caution on hard and
    easy options.
    """

    stat_checks: StatChecks = option.get("checks", {})
    modifiers: list[Modifier] = []

    for scale, score in personality_of(character).items():
        info = PERSONALITY[scale]
        amount = sum(
            per_point * score
            for stat, per_point in info.get("checks", {}).items()
            if stat in stat_checks
        )

        if difficulty == "hard":
            amount += info.get("hard_options", 0) * score
        elif difficulty == "easy":
            amount -= info.get("hard_options", 0) * score

        if amount:
            modifiers.append((trait_label(scale, score), amount))

    return modifiers


def personality_normals(character: Character) -> dict[str, int]:
    """How far each stat's everyday normal moves, {stat: shift}."""

    shifts: dict[str, int] = {}

    for scale, score in personality_of(character).items():
        for stat, per_point in PERSONALITY[scale].get("normals", {}).items():
            shifts[stat] = shifts.get(stat, 0) + per_point * score

    return shifts


def personality_weight(event: Event, character: Character) -> float:
    """How much likelier (or rarer) an event is for this personality."""

    category = event.get("category")
    multiplier: float = 1

    for scale, score in personality_of(character).items():
        per_point = PERSONALITY[scale].get("categories", {}).get(category, 0)
        multiplier *= max(0.25, 1 + per_point * score)

    return multiplier
