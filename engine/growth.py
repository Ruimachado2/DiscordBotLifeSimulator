"""
How a life changes as it goes: momentum (streaks of successes or
failures) and the personality slowly growing from the community's
choices and the way the character lives.
"""

import json

from .data.constants import (
    FAILURES_TO_BE_IN_A_SLUMP,
    HIGH_SUCCESS,
    MILD_SUCCESS,
    MOMENTUM_BONUS,
    SUCCESSES_TO_BE_ON_A_ROLL,
)
from .data.emojis import EMOJI
from .data.personality import (
    CHOICE_CHECKS,
    LEANING_TO_CHANGE_PERSONALITY,
    PERSONALITY,
    SCORE_MAX,
    SCORE_MIN,
    STAT_LEANING_PER_DAY,
    STAT_LEANINGS,
)
from .effects import resolve_effects
from .helpers import stat_value
from .personality import personality_of, trait_label
from .types import Character, Modifier, Option, StatChecks

# How far a choice or a day leans each personality scale, {scale: points}.
Leanings = dict[str, float]

# -----------------------------------
# MOMENTUM
# -----------------------------------


def next_momentum(momentum: int, level: int) -> int:
    """
    The streak after today's result: positive counts high successes in
    a row, negative counts failures in a row. A mild success ends both.
    """

    if level >= HIGH_SUCCESS:
        return max(0, momentum) + 1

    if level >= MILD_SUCCESS:
        return 0

    return min(0, momentum) - 1


def momentum_modifiers(character: Character) -> list[Modifier]:
    """[(reason, amount)] for rolls: on a roll, or in a slump."""

    momentum = character.get("momentum") or 0

    if momentum >= SUCCESSES_TO_BE_ON_A_ROLL:
        return [(f"On a roll ({momentum} in a row)", MOMENTUM_BONUS)]

    if momentum <= -FAILURES_TO_BE_IN_A_SLUMP:
        return [(f"In a slump ({-momentum} in a row)", -MOMENTUM_BONUS)]

    return []


def momentum_text(character: Character) -> str:
    """e.g. "🔥 On a roll: 4 successes in a row" (empty if neither)."""

    momentum = character.get("momentum") or 0

    if momentum >= SUCCESSES_TO_BE_ON_A_ROLL:
        return f"{EMOJI.ON_A_ROLL} On a roll: {momentum} successes in a row (+{MOMENTUM_BONUS} to rolls)"

    if momentum <= -FAILURES_TO_BE_IN_A_SLUMP:
        return (
            f"{EMOJI.SLUMP} In a slump: {-momentum} failures in a row (-{MOMENTUM_BONUS} to rolls)"
        )

    return ""


def momentum_change_text(change: tuple[int, int] | None) -> str:
    """What today did to the streak, in words (empty if nothing notable)."""

    if not change:
        return ""

    old, new = change

    if new == SUCCESSES_TO_BE_ON_A_ROLL:
        return (
            f"{EMOJI.ON_A_ROLL} On a roll! {new} high successes in a row: "
            f"+{MOMENTUM_BONUS} to every roll until the streak breaks."
        )

    if new == -FAILURES_TO_BE_IN_A_SLUMP:
        return (
            f"{EMOJI.SLUMP} In a slump: {-new} failures in a row. "
            f"-{MOMENTUM_BONUS} to every roll until something works."
        )

    if old >= SUCCESSES_TO_BE_ON_A_ROLL and new < SUCCESSES_TO_BE_ON_A_ROLL:
        return "The winning streak is over."

    if old <= -FAILURES_TO_BE_IN_A_SLUMP and new > -FAILURES_TO_BE_IN_A_SLUMP:
        return "The slump is over."

    return ""


# -----------------------------------
# PERSONALITY GROWTH
# -----------------------------------


def leanings_of(character: Character) -> Leanings:
    raw = character.get("leanings") or "{}"
    return json.loads(raw) if isinstance(raw, str) else dict(raw)


def option_leanings(option: Option, character: Character) -> Leanings:
    """What picking this option says about the character, {scale: value}."""

    leanings: Leanings = {}
    stat_checks: StatChecks = option.get("checks", {})

    for stat, scale in CHOICE_CHECKS.items():
        if stat_checks.get(stat, 0) > 0:
            leanings[scale] = 1

    difficulty = option.get("difficulty", "normal")
    leanings["daring"] = {"hard": 1, "easy": -1}.get(difficulty, 0)

    money = resolve_effects(option.get("effects", {}), character).get("money", 0)
    leanings["spender"] = (money < 0) - (money > 0)

    income = (option.get("sets") or {}).get("income")

    if isinstance(income, str):
        leanings["driven"] = 1 if income.startswith("+") else -1
    elif isinstance(income, int):
        leanings["driven"] = 1 if income > character["income"] else -1

    return leanings


def choice_leanings(picked: Option, offered: list[Option], character: Character) -> Leanings:
    """
    The picked option's leanings compared with the average of the
    options on offer, so choosing at random leans nowhere.
    """

    if not offered:
        return {}

    each = [option_leanings(option, character) for option in offered]
    mine = option_leanings(picked, character)
    scales = set(mine).union(*each)

    return {
        scale: mine.get(scale, 0) - sum(o.get(scale, 0) for o in each) / len(each)
        for scale in scales
    }


def stat_leanings(character: Character) -> Leanings:
    """Leanings from living at the extremes of a stat today."""

    leanings: Leanings = {}

    for stat, (scale, high, low) in STAT_LEANINGS.items():
        value = stat_value(character, stat)

        if high is not None and value >= high:
            leanings[scale] = leanings.get(scale, 0) + STAT_LEANING_PER_DAY
        elif low is not None and value <= low:
            leanings[scale] = leanings.get(scale, 0) - STAT_LEANING_PER_DAY

    return leanings


def grow_personality(
    character: Character, *leaning_sets: Leanings
) -> tuple[str, str, list[tuple[str, int, int]]]:
    """
    Add today's leanings. Returns the new (personality, leanings) to
    store, and the scales that moved as [(scale, old, new)].
    """

    scores = personality_of(character)
    leanings = leanings_of(character)
    moved: list[tuple[str, int, int]] = []

    for extra in leaning_sets:
        for scale, value in extra.items():
            if scale in PERSONALITY and value:
                leanings[scale] = leanings.get(scale, 0) + value

    for scale, value in list(leanings.items()):
        if abs(value) < LEANING_TO_CHANGE_PERSONALITY:
            continue

        old = scores.get(scale, 0)
        new = max(SCORE_MIN, min(SCORE_MAX, old + (1 if value > 0 else -1)))
        leanings[scale] = 0

        if new != old:
            scores[scale] = new
            moved.append((scale, old, new))

    leanings = {s: round(v, 2) for s, v in leanings.items() if v}

    return json.dumps(scores), json.dumps(leanings), moved


def personality_changes(
    character_before: Character, character_after: Character
) -> list[tuple[str, int, int]]:
    """Scales whose score differs between two characters: [(s, old, new)]."""

    old, new = personality_of(character_before), personality_of(character_after)

    return [
        (scale, old.get(scale, 0), new.get(scale, 0))
        for scale in PERSONALITY
        if old.get(scale, 0) != new.get(scale, 0)
    ]


def growth_text(scale: str, old: int, new: int) -> str:
    """e.g. "Daring → Very daring", "Shy → Balanced"."""

    def label(score: int) -> str:
        return trait_label(scale, score) if score else "Balanced"

    return f"{label(old)} → {label(new)}"
