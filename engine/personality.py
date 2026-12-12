"""
Personality: rolling a new life's personality, describing it, and the
effects of each scale (see data/personality.py for the numbers).
"""

import json
import random

from .data.personality import (
    PERSONALITY,
    SCORE_CHANCES,
    SCORE_MAX,
    SCORE_MIN,
)


def personality_of(character):
    """The character's scores, {scale: score}, without the zeros."""

    raw = character.get("personality") or "{}"
    scores = json.loads(raw) if isinstance(raw, str) else dict(raw)

    return {scale: score for scale, score in scores.items()
            if scale in PERSONALITY and score}


def roll_personality():
    """A random personality for a new life, as stored (JSON)."""

    scores, chances = zip(*SCORE_CHANCES.items())

    return json.dumps({
        scale: random.choices(scores, chances)[0] for scale in PERSONALITY
    })


def change_personality(character, changes):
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


def trait_label(scale, score):
    """e.g. "Very outgoing", "Shy" (empty for 0)."""

    info = PERSONALITY[scale]
    word = info["high"] if score > 0 else info["low"]

    if abs(score) >= 2:
        return f"Very {word[0].lower()}{word[1:]}"

    return word


def personality_traits(character):
    """[(emoji, label, description)] for every scale that isn't 0."""

    traits = []

    for scale, score in personality_of(character).items():
        info = PERSONALITY[scale]
        side = "high" if score > 0 else "low"
        traits.append((info["emoji"], trait_label(scale, score),
                       info[f"{side}_description"]))

    return traits


def personality_text(character):
    """e.g. "Very outgoing, Cautious, Big spender"."""

    labels = [label for _, label, _ in personality_traits(character)]

    return ", ".join(labels) if labels else "Perfectly balanced"


def personality_amount(character, effect):
    """The total of one special effect (wages, lonely_below...)."""

    return sum(
        PERSONALITY[scale].get(effect, 0) * score
        for scale, score in personality_of(character).items()
    )


def personality_modifiers(option, character, difficulty):
    """
    Roll modifiers from the personality, as [(reason, amount)]: scales
    whose stats the option checks, and daring or caution on hard and
    easy options.
    """

    checks = option.get("checks", {})
    modifiers = []

    for scale, score in personality_of(character).items():
        info = PERSONALITY[scale]
        amount = sum(per_point * score
                     for stat, per_point in info.get("checks", {}).items()
                     if stat in checks)

        if difficulty == "hard":
            amount += info.get("hard_options", 0) * score
        elif difficulty == "easy":
            amount -= info.get("hard_options", 0) * score

        if amount:
            modifiers.append((trait_label(scale, score), amount))

    return modifiers


def personality_normals(character):
    """How far each stat's everyday normal moves, {stat: shift}."""

    shifts = {}

    for scale, score in personality_of(character).items():
        for stat, per_point in PERSONALITY[scale].get("normals", {}).items():
            shifts[stat] = shifts.get(stat, 0) + per_point * score

    return shifts


def personality_weight(event, character):
    """How much likelier (or rarer) an event is for this personality."""

    category = event.get("category")
    multiplier = 1

    for scale, score in personality_of(character).items():
        per_point = PERSONALITY[scale].get("categories", {}).get(category, 0)
        multiplier *= max(0.25, 1 + per_point * score)

    return multiplier
