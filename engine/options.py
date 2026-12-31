"""
Conditions and options: which events and options a character can
take, and the extra options (fate, veto) added to a poll.
"""

import random
from typing import Any, cast

from .cast import cast_problems
from .data.constants import FATE_CHANCE, FATE_OPTION, VETO_OPTION
from .demon import demon_option
from .effects import money_cost
from .experiences import experience_problems
from .factions import reputation
from .injuries import injuries_of
from .items import artefacts_of
from .mutations import mutation_option, mutations_of
from .past import past_problems
from .personality import personality_of
from .places import days_away
from .town_ties import town_problems
from .types import Character, Conditions, Event, Option
from .witch import frog_option


def unmet_conditions(
    conditions: Conditions | None, character: Character, first_only: bool = False
) -> list[str]:
    """
    Readable reasons why conditions aren't met; empty if they are.

    {"money": {"min": 10}}            a range (min and/or max)
    {"living": "parents"}             an exact value
    {"living": ["shared", "own_place"]}  one of several values
    {"flags": ["abducted", "-famous"]}   has / hasn't these flags
    {"personality": {"daring": {"min": 1}}}  personality scores
    {"rep": {"frogs": {"min": 4}}}       standing with a faction
    {"cast": {"rival": {"max": -3}}}     the recurring cast (data/cast.py)
    {"days_away": {"min": 5}}            days since arriving where they
                                         are (places.py)
    {"mutations": {"min": 2}}            how many mutations they have
    {"injuries": {"min": 1}}             how many injuries they have
    {"artefacts": {"min": 1}}            how many strange mood artefacts
    {"experiences": ["driving", "-x"]}  has / hasn't these life
                                         experiences (experiences.py)
    {"happened": [{"event": "id", "option": "key", "outcome": "win"}]}
                                         what did / didn't happen earlier
    {"not_happened": [...]}              in this life (past.py)

    first_only stops at the first field that isn't met, for when only
    "yes or no" is wanted (meets_conditions()).
    """

    reasons: list[str] = []

    for field, rule in (conditions or {}).items():
        if first_only and reasons:
            return reasons

        if field == "flags":
            # {"flags": ["abducted", "-famous"]}: needs abducted, not famous.
            have = set(character.get("flags", []))

            for flag in rule:
                if flag.startswith("-") and flag[1:] in have:
                    reasons.append(f"has flag {flag[1:]}")
                elif not flag.startswith("-") and flag not in have:
                    reasons.append(f"needs flag {flag}")

            continue

        if field == "rep":
            # {"rep": {"frogs": {"min": 4}}}: standing with a faction.
            standing = reputation()

            for key, limits in rule.items():
                if standing[key] < limits.get("min", -99):
                    reasons.append(f"{key} standing {standing[key]} < {limits['min']}")
                if standing[key] > limits.get("max", 99):
                    reasons.append(f"{key} standing {standing[key]} > {limits['max']}")

            continue

        if field == "cast":
            # {"cast": {"rival": "met"}}: the recurring cast (cast.py).
            reasons += cast_problems(rule)
            continue

        if field in ("happened", "not_happened"):
            # Read once below, with the other one, so skip it here.
            continue

        if field == "town":
            # {"town": {"feud": {"min": 1}}}: goings-on (town_ties.py).
            reasons += town_problems(rule)
            continue

        if field == "experiences":
            # {"experiences": ["driving"]}: things that have happened.
            reasons += experience_problems(rule)
            continue

        if field == "personality":
            scores = personality_of(character)

            for scale, limits in rule.items():
                score = scores.get(scale, 0)

                if score < limits.get("min", -99):
                    reasons.append(f"{scale} {score} < {limits['min']}")
                if score > limits.get("max", 99):
                    reasons.append(f"{scale} {score} > {limits['max']}")

            continue

        # Any other field is a column of the character, named by the card
        # (or the days spent where they are).
        if field == "days_away":
            value = days_away(character)
        elif field == "mutations":
            value = len(mutations_of(character))
        elif field == "artefacts":
            value = len(artefacts_of(character))
        elif field == "injuries":
            value = len(injuries_of(character))
        else:
            value = cast(dict[str, Any], character)[field]

        if isinstance(rule, dict):
            if "min" in rule and value < rule["min"]:
                reasons.append(f"{field} {value} < {rule['min']}")

            if "max" in rule and value > rule["max"]:
                reasons.append(f"{field} {value} > {rule['max']}")

        elif isinstance(rule, (list, tuple)):
            if value not in rule:
                reasons.append(f"{field} is {value}, needs {'/'.join(rule)}")

        elif value != rule:
            reasons.append(f"{field} is {value}, needs {rule}")

    # {"happened": [...]} and {"not_happened": [...]}: what happened earlier
    # in this life (past.py).
    if first_only and reasons:
        return reasons

    if conditions and ("happened" in conditions or "not_happened" in conditions):
        reasons += past_problems(
            conditions.get("happened"), conditions.get("not_happened"), character
        )

    return reasons


def meets_conditions(conditions: Conditions | None, character: Character) -> bool:
    if not conditions:
        return True

    # Most cards that are ruled out are ruled out by a flag, and that is
    # by far the quickest thing to check, so it goes first.
    if "flags" in conditions:
        have = character.get("flags", [])

        for flag in conditions["flags"]:
            if flag.startswith("-"):
                if flag[1:] in have:
                    return False
            elif flag not in have:
                return False

    return not unmet_conditions(conditions, character, first_only=True)


def option_blockers(option: Option, character: Character) -> list[str]:
    """Why an option can't be picked right now; empty if it can."""

    reasons = unmet_conditions(option.get("conditions"), character)
    cost = money_cost(option, character)

    if cost and character["money"] < cost:
        reasons.append(f"costs {cost}, only {character['money']} money")

    return reasons


def can_pick(option: Option, character: Character) -> bool:
    """not option_blockers(), without working out every reason."""

    if not meets_conditions(option.get("conditions"), character):
        return False

    cost = money_cost(option, character)
    return not cost or character["money"] >= cost


def real_options(event: Event, character: Character) -> list[Option]:
    """The event's own options the character can pick right now."""

    return [option for option in event["options"] if can_pick(option, character)]


def fate_offered(event: Event, character: Character) -> bool:
    """
    Does today's poll get a "Let fate decide" option? Decided from the
    life's fate seed, the day and the event, so it's the same every time
    it's asked during a poll (and in a replay).
    """

    draw = random.Random(
        f"{character.get('fate_seed', 0)}:{character['day']}:{event['id']}"
    ).random()

    return draw < FATE_CHANCE


def available_options(event: Event, character: Character) -> list[Option]:
    """
    The options offered in the poll: the event's own options the
    character can pick, the witch's frog option (witch.py), sometimes a mutation's option (mutations.py) or
    the demon's (demon.py),
    and sometimes "Let fate decide" at the end.

    The character doesn't change while a poll is open, so this returns
    the same list (and the same vote indexes) for the whole poll.
    """

    options = real_options(event, character)

    # With the witch's stolen powers, somebody can always be made a frog.
    hex_option = frog_option(event, character, len(options))

    if hex_option and options:
        options.append(hex_option)

    # A mutant sometimes gets one of their mutations' options too.
    mutant_options = mutation_option(event, character, len(options))

    if mutant_options and len(options) >= 2:
        options.append(mutant_options)

    # The mischievous demon sometimes offers to handle it (demon.py).
    demon_options = demon_option(event, character, len(options))

    if demon_options and len(options) >= 2:
        options.append(demon_options)

    if len(options) >= 2 and not event.get("no_vote") and fate_offered(event, character):
        options.append(FATE_OPTION)

    # With a community token, the event can be vetoed.
    if character.get("tokens") and not event.get("no_vote") and not event.get("no_tokens"):
        options.append(VETO_OPTION)

    return options
