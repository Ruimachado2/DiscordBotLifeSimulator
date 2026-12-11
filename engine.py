"""
The game rules, with no Discord code.

Both the Discord bot (game.py) and the offline tester (playtest.py) use
these functions, so testing offline exercises exactly the same logic the
players get.
"""

import random

import database
from events import EVENTS


# Largest bonus or penalty the character's state can add to a roll.
MAX_MODIFIER = 6

# How many recent events are kept out of the draw to avoid repeats.
RECENT_EVENTS_BLOCKED = 5

STATS = ("happiness", "health", "intelligence", "social", "money", "stress")

# Outcome level -> how much of an option's effects are applied.
# Negative values reverse the effects.
OUTCOME_MULTIPLIERS = {
    5: 1.5,    # Critical success
    4: 1,      # Success
    3: 0.5,    # Mixed success
    2: -0.25,  # Partial failure
    1: -0.5,   # Failure
    0: -1,     # Critical failure
}


# -----------------------------------
# CONDITIONS AND OPTIONS
# -----------------------------------

def unmet_conditions(conditions, character):
    """Readable reasons why a condition isn't met; empty if it is."""

    reasons = []

    for stat, bounds in (conditions or {}).items():
        value = character[stat]

        if "min" in bounds and value < bounds["min"]:
            reasons.append(f"{stat} {value} < {bounds['min']}")

        if "max" in bounds and value > bounds["max"]:
            reasons.append(f"{stat} {value} > {bounds['max']}")

    return reasons


def meets_conditions(conditions, character):
    """True when every stat is within its {"min": x, "max": y} range."""

    return not unmet_conditions(conditions, character)


def available_options(event, character):
    """
    The options offered for this event given the character's state.

    The character doesn't change while a poll is open, so this returns
    the same list (and the same vote indexes) for the whole poll.
    """

    return [
        option for option in event["options"]
        if meets_conditions(option.get("conditions"), character)
    ]


# -----------------------------------
# ROLL MODIFIERS
# -----------------------------------

def roll_modifiers(option, character):
    """
    The bonuses and penalties added to the D20 for this option,
    as a list of (reason, amount).
    """

    modifiers = []

    # Stats relevant to this option: each 10 points away from 50
    # is worth 1, averaged over the stats checked.
    checks = option.get("checks", {})

    if checks:
        total = sum(
            (character[stat] - 50) * direction
            for stat, direction in checks.items()
        )
        skill = round(total / len(checks) / 10)

        if skill:
            names = ", ".join(stat.capitalize() for stat in checks)
            modifiers.append((names, skill))

    # General state that affects everything you do.
    if character["stress"] >= 80:
        modifiers.append(("Overwhelmed by stress", -2))

    if character["health"] <= 25:
        modifiers.append(("Poor health", -2))

    if character["happiness"] <= 20:
        modifiers.append(("Feeling low", -1))
    elif character["happiness"] >= 80:
        modifiers.append(("In high spirits", 1))

    return modifiers


def total_modifier(modifiers):
    total = sum(amount for _, amount in modifiers)
    return max(-MAX_MODIFIER, min(MAX_MODIFIER, total))


def format_modifier(amount):
    return f"+{amount}" if amount >= 0 else str(amount)


# -----------------------------------
# CHOOSING THE DAY'S EVENT
# -----------------------------------

def past_event_ids():
    """Ids of every event that has already happened."""

    ids = set()

    for event_id, title in database.get_past_events():
        if event_id:
            ids.add(event_id)
        else:
            # Saved before ids were recorded: match by title.
            ids.update(e["id"] for e in EVENTS if e["title"] == title)

    return ids


def recent_event_titles():
    history = database.get_history()
    return {item["event_title"] for item in history[:RECENT_EVENTS_BLOCKED]}


def event_blockers(event, character, happened):
    """
    Readable reasons why an event can't happen right now (ignoring the
    recent-repeat rule); empty if it can.
    """

    reasons = []

    if not event["min_age"] <= character["age"] <= event["max_age"]:
        reasons.append(
            f"age {character['age']} not in "
            f"{event['min_age']}-{event['max_age']}"
        )

    reasons += unmet_conditions(event.get("conditions"), character)

    options = len(available_options(event, character))

    if options < 2:
        reasons.append(f"only {options} option(s) available")

    missing = [r for r in event.get("requires", []) if r not in happened]

    if missing:
        reasons.append(f"needs {', '.join(missing)} first")

    if event.get("once") and event["id"] in happened:
        reasons.append("already happened (once)")

    return reasons


def eligible_events(character, happened, recent_titles):
    """
    The events that could be picked today, and which rule produced the
    list: "normal", "allowing repeats" or "fallback".
    """

    possible = [
        event for event in EVENTS
        if not event_blockers(event, character, happened)
    ]

    fresh = [e for e in possible if e["title"] not in recent_titles]

    if fresh:
        return fresh, "normal"

    if possible:
        return possible, "allowing repeats"

    # Nothing fits: fall back to any ordinary event (no state
    # conditions, story requirements or one-time rule).
    fallback = [
        event for event in EVENTS
        if not event.get("conditions")
        and not event.get("requires")
        and not event.get("once")
    ]

    return fallback, "fallback"


def choose_event(character=None):
    if character is None:
        character = database.get_character()

    eligible, _ = eligible_events(
        character, past_event_ids(), recent_event_titles()
    )

    weights = [event.get("weight", 1) for event in eligible]

    return random.choices(eligible, weights=weights)[0]


# -----------------------------------
# VOTES, DICE AND EFFECTS
# -----------------------------------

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
        return "Critical failure", 0

    if roll == 20:
        return "Critical success", 5

    total = max(2, min(19, total))

    if total <= 5:
        return "Failure", 1

    if total <= 9:
        return "Partial failure", 2

    if total <= 14:
        return "Mixed success", 3

    return "Success", 4


def calculate_effects(effects, outcome_level):
    """The stat changes an option's effects produce at this outcome."""

    multiplier = OUTCOME_MULTIPLIERS[outcome_level]

    return {
        stat: int(amount * multiplier)
        for stat, amount in effects.items()
    }


def resolve_option(option, character, roll=None):
    """
    Roll the dice for an option and work out what happens, without
    changing anything. Pass roll to force a dice result.
    """

    modifiers = roll_modifiers(option, character)
    modifier = total_modifier(modifiers)

    if roll is None:
        roll = random.randint(1, 20)

    total = roll + modifier
    outcome, level = calculate_outcome(roll, total)

    return {
        "roll": roll,
        "modifiers": modifiers,
        "modifier": modifier,
        "modifier_capped": modifier != sum(a for _, a in modifiers),
        "total": total,
        "outcome": outcome,
        "level": level,
        "multiplier": OUTCOME_MULTIPLIERS[level],
        "effects": calculate_effects(option["effects"], level),
        "narrative": option["success"] if level >= 3 else option["failure"],
    }
