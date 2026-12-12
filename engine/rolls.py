"""
Votes and dice: voting bonuses, picking the winner, the outcome
level of a roll and what the chosen option does.
"""

import random

from .data.constants import (
    CRITICAL_FAILURE,
    CRITICAL_SUCCESS,
    DEFAULT_FAILURE_MULTIPLIERS,
    FAILURE,
    FAILURE_EFFECT_MULTIPLIERS,
    MIXED_SUCCESS,
    OUTCOME_NAMES,
    OUTCOME_TEXTS,
    PARTIAL_FAILURE,
    REWARD_MULTIPLIERS,
    STREAK_BONUS,
    STREAK_DAYS,
    SUCCESS,
    TORN_PENALTY,
    TORN_RATIO,
    UNANIMOUS_BONUS,
    UNANIMOUS_MIN_VOTERS,
)
from .effects import difficulty_of, resolve_effects, resolve_sets
from .helpers import is_good, merge, scale
from .modifiers import roll_modifiers, total_modifier
from .options import available_options


def vote_modifiers(votes, winner, streak):
    """
    Roll modifiers from how the community voted, as (reason, amount):
    agreement, a close split, and the turnout streak.
    """

    modifiers = []
    voters = sum(votes.values())
    counts = sorted(votes.values(), reverse=True)

    if voters >= UNANIMOUS_MIN_VOTERS and votes.get(winner) == voters:
        modifiers.append(("The community agrees", UNANIMOUS_BONUS))
    elif len(counts) >= 2 and voters >= 2 and \
            counts[1] >= counts[0] * TORN_RATIO:
        modifiers.append(("The community is torn", TORN_PENALTY))

    if streak >= STREAK_DAYS:
        modifiers.append((f"Turnout streak ({streak} days)", STREAK_BONUS))

    return modifiers


def no_vote_choice(event, character):
    """
    For a "no_vote" event (a werewolf's full moon): nobody votes, the
    option is picked at random. Returns its index.
    """

    return random.randrange(len(available_options(event, character)))


def pick_winner(votes):
    """
    The winning option index from {option_index: vote_count}, and the
    list of tied options (a tie is settled randomly).
    """

    highest = max(votes.values())
    tied = [index for index, count in votes.items() if count == highest]

    return random.choice(tied), tied


def calculate_outcome(roll, total):
    """
    A natural 1 or 20 is always a critical. Otherwise the roll plus the
    character's modifier decides, kept between 2 and 19 so only the
    natural roll can produce a critical.
    """

    if roll == 1:
        level = CRITICAL_FAILURE
    elif roll == 20:
        level = CRITICAL_SUCCESS
    else:
        total = max(2, min(19, total))
        level = (FAILURE if total <= 5 else PARTIAL_FAILURE if total <= 9
                 else MIXED_SUCCESS if total <= 14 else SUCCESS)

    return OUTCOME_NAMES[level], level


def resolve_option(option, character, roll=None, extra_modifiers=()):
    """
    Roll the dice for an option and work out what happens, without
    changing anything. Pass roll to force a dice result, and
    extra_modifiers for bonuses from outside the option (votes, fate).

    An option's effects are split in two:
    - costs (bad for you: money spent, stress, injuries) always happen;
    - rewards (good for you) depend on the roll. A success gives them,
      a failure takes them away, or applies "failure_effects" instead.
    """

    modifiers = roll_modifiers(option, character) + list(extra_modifiers)
    state_modifier = total_modifier(modifiers)
    difficulty, difficulty_bonus, reward_scale = difficulty_of(option)
    modifier = state_modifier + difficulty_bonus
    capped = state_modifier != sum(amount for _, amount in modifiers)

    if difficulty_bonus:
        modifiers = modifiers + [(f"{difficulty} option", difficulty_bonus)]

    if roll is None:
        roll = random.randint(1, 20)

    total = roll + modifier
    outcome, level = calculate_outcome(roll, total)

    effects = resolve_effects(option["effects"], character)
    rewards = {s: v for s, v in effects.items() if is_good(s, v)}
    costs = {s: v for s, v in effects.items() if not is_good(s, v)}
    succeeded = level >= MIXED_SUCCESS

    # The difficulty scales what's at stake on the reward side.
    if succeeded:
        multiplier = REWARD_MULTIPLIERS[level] * reward_scale
        roll_changes = scale(rewards, multiplier)
    elif "failure_effects" in option:
        multiplier = FAILURE_EFFECT_MULTIPLIERS[level]
        roll_changes = scale(
            resolve_effects(option["failure_effects"], character), multiplier
        )
    else:
        multiplier = DEFAULT_FAILURE_MULTIPLIERS[level] * reward_scale
        roll_changes = scale(rewards, multiplier)

    # Wild extras on a natural 20 or 1, on top and never scaled: the
    # lottery jackpot, the day everything goes wrong at once.
    extreme = {CRITICAL_SUCCESS: "critical_success_effects",
               CRITICAL_FAILURE: "critical_failure_effects"}.get(level)

    if extreme and extreme in option:
        roll_changes = merge(
            roll_changes, resolve_effects(option[extreme], character)
        )

        # "=N" means the stat ends the day's roll at exactly N, whatever
        # else the option did to it.
        for stat, value in option[extreme].items():
            if isinstance(value, str) and value.startswith("="):
                roll_changes[stat] = (int(value[1:]) - character[stat]
                                      - costs.get(stat, 0))

    sets = resolve_sets(
        option.get("sets" if succeeded else "failure_sets"), character
    )
    flag_changes = sets.pop("flags", [])

    # A card changes the personality only once per life, however often
    # the event comes back (a "shaped_by_<event>" flag remembers it).
    if "personality" in sets:
        shaped = f"shaped_by_{option.get('event_id')}"

        if shaped in character.get("flags", []):
            del sets["personality"]
        else:
            flag_changes.append(shaped)

    followup = option.get("followup" if succeeded else "failure_followup")
    deadly = option.get("deadly") if level == CRITICAL_FAILURE else None

    return {
        "roll": roll,
        "modifiers": modifiers,
        "modifier": modifier,
        "modifier_capped": capped,
        "difficulty": option.get("difficulty", "normal"),
        "total": total,
        "outcome": outcome,
        "level": level,
        "multiplier": multiplier,
        "uses_failure_effects": level < MIXED_SUCCESS
        and "failure_effects" in option,
        "costs": costs,
        "roll_changes": roll_changes,
        "effects": merge(costs, roll_changes),
        "sets": sets,
        "flag_changes": flag_changes,
        "followup": followup,
        "deadly": deadly,
        "narrative": narrative(option, level, deadly),
    }


def narrative(option, level, deadly=None):
    """What happened: the card's text for the outcome."""

    if deadly:
        return f"☠️ {deadly}."

    return option[OUTCOME_TEXTS[level]]
