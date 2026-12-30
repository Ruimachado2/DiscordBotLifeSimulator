"""
Votes and dice: voting bonuses, picking the winner, the outcome
level of a roll and what the chosen option does.
"""

import random
from collections.abc import Iterable
from typing import cast

from .data.constants import (
    CRITICAL_FAILURE,
    CRITICAL_SUCCESS,
    CUPIDS_CHARM_CATEGORIES,
    CUPIDS_CHARM_FLAG,
    DEFAULT_FAILURE_MULTIPLIERS,
    DIFFICULTY,
    FAILURE_EFFECT_MULTIPLIERS,
    HIGH_FAILURE,
    HIGH_SUCCESS,
    MILD_FAILURE,
    MILD_SUCCESS,
    OUTCOME_NAMES,
    OUTCOME_TEXTS,
    REWARD_MULTIPLIERS,
    RUNNER_UP_SHARE_TO_BE_TORN,
    SECOND_THOUGHT_FLAG,
    SECOND_THOUGHT_USED_FLAGS,
    SECOND_THOUGHT_USES,
    STREAK_BONUS,
    STREAK_DAYS_TO_GET_BONUS,
    TORN_PENALTY,
    TOTAL_TO_GET_HIGH_SUCCESS,
    TOTAL_TO_GET_MILD_FAILURE,
    TOTAL_TO_GET_MILD_SUCCESS,
    UNANIMOUS_BONUS,
    VOTERS_TO_GET_UNANIMOUS_BONUS,
)
from .data.emojis import EMOJI
from .effects import difficulty_of, exact_target, resolve_effects, resolve_sets
from .helpers import is_good, merge, scale, stat_value
from .injuries import resolve_injuries, split_injury_changes
from .items import resolve_item_losses
from .modifiers import roll_modifiers, total_modifier
from .mutations import resolve_random_mutations, split_new_mutations
from .options import available_options, meets_conditions
from .town_stories import truth_level
from .types import Character, Event, Modifier, Option, RollResult, VoteCounts
from .wanted import resolve_wanted


def vote_modifiers(votes: VoteCounts | None, winner: int | None, streak: int) -> list[Modifier]:
    """
    Roll modifiers from how the community voted, as (reason, amount):
    agreement, a close split, and the turnout streak.
    """
    if votes is None:
        return []

    modifiers: list[Modifier] = []
    voter_count = sum(votes.values())
    counts = sorted(votes.values(), reverse=True)

    if (
        voter_count >= VOTERS_TO_GET_UNANIMOUS_BONUS
        and winner is not None
        and votes.get(winner) == voter_count
    ):
        modifiers.append(("The community agrees", UNANIMOUS_BONUS))
    elif (
        len(counts) >= 2
        and voter_count >= 2
        and counts[1] >= counts[0] * RUNNER_UP_SHARE_TO_BE_TORN
    ):
        modifiers.append(("The community is torn", TORN_PENALTY))

    if streak >= STREAK_DAYS_TO_GET_BONUS:
        modifiers.append((f"Turnout streak ({streak} days)", STREAK_BONUS))

    return modifiers


def no_vote_choice(event: Event, character: Character) -> int:
    """
    For a "no_vote" event (a werewolf's full moon): nobody votes, the
    option is picked at random. Returns its index.
    """

    return random.randrange(len(available_options(event, character)))


def pick_winner(votes: VoteCounts) -> tuple[int, list[int]]:
    """
    The winning option index from {option_index: vote_count}, and the
    list of tied options (a tie is settled randomly).
    """

    highest = max(votes.values())
    tied = [index for index, count in votes.items() if count == highest]

    return random.choice(tied), tied


def calculate_outcome(roll: int, total: int) -> tuple[str, int]:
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
        level = (
            HIGH_FAILURE
            if total < TOTAL_TO_GET_MILD_FAILURE
            else MILD_FAILURE
            if total < TOTAL_TO_GET_MILD_SUCCESS
            else MILD_SUCCESS
            if total < TOTAL_TO_GET_HIGH_SUCCESS
            else HIGH_SUCCESS
        )

    return OUTCOME_NAMES[level], level


def deciding_modifier(result: RollResult) -> Modifier | None:
    """
    The one modifier that made the difference: without it, a success would
    have been a failure (or the other way round). The biggest one if several
    would do. None on a natural 1 or 20, or when the dice alone decided.
    """

    if result["roll"] in (1, 20):
        return None

    bonus = DIFFICULTY[result["difficulty"]][1]
    # The difficulty is listed last and belongs to the option, not the character.
    state = result["modifiers"][:-1] if bonus else result["modifiers"]
    succeeded = result["level"] >= MILD_SUCCESS
    decided = []

    for index, (reason, amount) in enumerate(state):
        others = state[:index] + state[index + 1 :]
        _, level = calculate_outcome(
            result["roll"], result["roll"] + total_modifier(others) + bonus
        )

        if (level >= MILD_SUCCESS) != succeeded:
            decided.append((reason, amount))

    return max(decided, key=lambda modifier: abs(modifier[1])) if decided else None


def second_thought(character: Character) -> tuple[int, list[str], str]:
    """
    The Sad Moon's Second Thought at work on a natural 1: the new roll, the
    flag changes that use up one of its rerolls, and what players are told.
    """

    roll = random.randint(1, 20)
    used = sum(flag in character["flags"] for flag in SECOND_THOUGHT_USED_FLAGS)
    left = SECOND_THOUGHT_USES - used - 1

    if left > 0:
        changes = [SECOND_THOUGHT_USED_FLAGS[used]]
        remaining = f"{left} left"
    else:
        changes = [f"-{flag}" for flag in (SECOND_THOUGHT_FLAG, *SECOND_THOUGHT_USED_FLAGS)]
        remaining = "that was the last one, and it fades away"

    news = (
        f"{EMOJI.SECOND_THOUGHT} The Sad Moon's Second Thought: a natural 1 became "
        f"a {roll} ({remaining})."
    )
    return roll, changes, news


def resolve_option(
    option: Option,
    character: Character,
    roll: int | None = None,
    extra_modifiers: Iterable[Modifier] = (),
) -> RollResult:
    """
    Roll the dice for an option and work out what happens, without
    changing anything. Pass roll to force a dice result, and
    extra_modifiers for bonuses from outside the option (votes, fate).
    An owner of Cupid's Charm always rolls 20 on love options, and an owner
    of the Sad Moon's Second Thought gets another go at a natural 1.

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
        modifiers = [*modifiers, (f"{difficulty} option", difficulty_bonus)]

    if roll is None:
        roll = (
            20
            if option.get("category") in CUPIDS_CHARM_CATEGORIES
            and CUPIDS_CHARM_FLAG in character["flags"]
            else random.randint(1, 20)
        )

    thought_changes: list[str] = []
    thought_news = ""

    if roll == 1 and SECOND_THOUGHT_FLAG in character["flags"]:
        roll, thought_changes, thought_news = second_thought(character)

    total = roll + modifier
    outcome, level = calculate_outcome(roll, total)

    # A story's hidden answer decides whether this is right (town_stories.py).
    if "answer" in option:
        level = truth_level(option, character, level)
        outcome = OUTCOME_NAMES[level]

    effects = resolve_effects(option["effects"], character)
    rewards = {s: v for s, v in effects.items() if is_good(s, v)}
    costs = {s: v for s, v in effects.items() if not is_good(s, v)}
    succeeded = level >= MILD_SUCCESS

    # The difficulty scales what's at stake on the reward side.
    if succeeded:
        multiplier = REWARD_MULTIPLIERS[level] * reward_scale
        roll_changes = scale(rewards, multiplier)
    elif "failure_effects" in option:
        multiplier = FAILURE_EFFECT_MULTIPLIERS[level]
        roll_changes = scale(resolve_effects(option["failure_effects"], character), multiplier)
    else:
        multiplier = DEFAULT_FAILURE_MULTIPLIERS[level] * reward_scale
        roll_changes = scale(rewards, multiplier)

    # Wild extras on a natural 20 or 1, on top and never scaled: the
    # lottery jackpot, the day everything goes wrong at once.
    extreme = (
        option.get("critical_success_effects")
        if level == CRITICAL_SUCCESS
        else option.get("critical_failure_effects")
        if level == CRITICAL_FAILURE
        else None
    )

    if extreme is not None:
        roll_changes = merge(roll_changes, resolve_effects(extreme, character))

        # "=N" means the stat ends the day's roll at exactly N, whatever
        # else the option did to it.
        for stat, value in extreme.items():
            if isinstance(value, str) and value.startswith("="):
                roll_changes[stat] = (
                    exact_target(value, stat_value(character, stat))
                    - stat_value(character, stat)
                    - costs.get(stat, 0)
                )

    # A bill or a breakage the outcome text describes: taken on exactly
    # that result, never scaled, and it never locks the option.
    lost = option.get("money_lost", {}).get(OUTCOME_TEXTS[level])

    if lost is not None:
        roll_changes = merge(roll_changes, resolve_effects({"money": lost}, character))

    # The other way round: a tip, a prize or a sale in the outcome text.
    gained = option.get("money_gained", {}).get(OUTCOME_TEXTS[level])

    if gained is not None:
        roll_changes = merge(roll_changes, resolve_effects({"money": gained}, character))
    # The same for trouble at work: only felt by someone with a job
    # (resolve_effects leaves job stats out otherwise).
    slipped = option.get("performance_lost", {}).get(OUTCOME_TEXTS[level])

    if slipped is not None:
        roll_changes = merge(roll_changes, resolve_effects({"job_performance": slipped}, character))

    sets = resolve_sets(option.get("sets") if succeeded else option.get("failure_sets"), character)

    # Extra sets for one outcome alone: a natural 20 (a keepsake), a mild
    # success, a plain failure, or a natural 1 (a lasting consequence of a disaster).
    extreme_sets = (
        option.get("critical_success_sets")
        if level == CRITICAL_SUCCESS
        else option.get("mild_success_sets")
        if level == MILD_SUCCESS
        else option.get("high_failure_sets")
        if level == HIGH_FAILURE
        else option.get("critical_failure_sets")
        if level == CRITICAL_FAILURE
        else None
    )

    # What the choice does by itself (whatever the roll), then that outcome's extras.
    for more_sets in filter(None, (option.get("choice_sets"), extreme_sets)):
        extra_sets = resolve_sets(more_sets, character)
        extra_flags = extra_sets.pop("flags", [])
        extra_rep = extra_sets.pop("rep", {})
        sets.update(extra_sets)
        if extra_flags:
            sets["flags"] = [*sets.get("flags", []), *extra_flags]
        if extra_rep:
            sets["rep"] = {**sets.get("rep", {}), **extra_rep}

    new_mutations, not_mutations = split_new_mutations(sets.pop("flags", []))
    injury_changes, other_flag_changes = split_injury_changes(not_mutations)
    flag_changes = (
        resolve_item_losses(other_flag_changes, character)
        + resolve_random_mutations(new_mutations, character)
        + resolve_injuries(injury_changes, character, level, merge(costs, roll_changes))
    )
    flag_changes = resolve_wanted(flag_changes, character) + thought_changes
    rep_changes = sets.pop("rep", {})

    # What the outcome text itself does to a faction, on top of the sets.
    for faction, change in option.get("standing", {}).get(OUTCOME_TEXTS[level], {}).items():
        rep_changes = {
            **rep_changes,
            faction: f"{int(rep_changes.get(faction, 0)) + int(change):+d}",
        }

    cast_changes = sets.pop("cast", {})
    # Only one best friend: the first one keeps the spot, so a name for a
    # second one is dropped.
    friend_name = sets.pop("friend_name", None)
    if "best_friend" in character["flags"]:
        friend_name = None
    experience_changes = sets.pop("experiences", [])
    partner_name = sets.pop("partner_name", None)

    # A card changes the personality only once per life, however often
    # the event comes back (a "shaped_by_<event>" flag remembers it).
    if "personality" in sets:
        shaped = f"shaped_by_{option.get('event_id')}"

        if shaped in character.get("flags", []):
            del sets["personality"]
        else:
            flag_changes.append(shaped)

    followup = option.get("followup") if succeeded else option.get("failure_followup")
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
        "uses_failure_effects": level < MILD_SUCCESS and "failure_effects" in option,
        "costs": costs,
        "roll_changes": roll_changes,
        "effects": merge(costs, roll_changes),
        "sets": sets,
        "flag_changes": flag_changes,
        "rep_changes": rep_changes,
        "cast_changes": cast_changes,
        "friend_name": friend_name,
        "partner_name": partner_name,
        "experience_changes": experience_changes,
        "followup": followup,
        "deadly": deadly,
        "second_thought": thought_news,
        "narrative": "\n\n".join(
            text for text in (thought_news, narrative(option, level, deadly, character)) if text
        ),
    }


def narrative(
    option: Option, level: int, deadly: str | None = None, character: Character | None = None
) -> str:
    """
    What happened: the card's text for the outcome, or the first of its
    "text_variants" that fits the character and has a text for it.
    """

    if deadly:
        return f"{EMOJI.DEADLY} {deadly}."

    # The text field is named by a variable, so mypy sees a plain dict.
    field = OUTCOME_TEXTS[level]

    if character is not None:
        for variant in option.get("text_variants", []):
            words = cast(dict[str, str], variant)

            if field in words and meets_conditions(variant["conditions"], character):
                return words[field]

    texts = cast(dict[str, str], option)
    return texts[field]
