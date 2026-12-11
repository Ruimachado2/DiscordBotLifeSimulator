"""
The game rules, with no Discord code.

Both the Discord bot (game.py) and the offline tester (playtest.py) use
these functions, so testing offline exercises exactly the same logic the
players get. The whole day is played by play_day(); everything else is
the pieces it is made of.
"""

import random

import database
from events import EVENTS


STATS = ("happiness", "health", "intelligence", "social", "money", "stress")

# Stats kept between 0 and 100. Money has no limit and can go negative.
BOUNDED_STATS = database.BOUNDED_STATS

# Largest bonus or penalty the character's state can add to a roll.
MAX_MODIFIER = 5

# How many recent events are kept out of the draw to avoid repeats.
RECENT_EVENTS_BLOCKED = 5

# Outcome levels.
CRITICAL_FAILURE, FAILURE, PARTIAL_FAILURE = 0, 1, 2
MIXED_SUCCESS, SUCCESS, CRITICAL_SUCCESS = 3, 4, 5

# How much of an option's rewards (its positive effects) you get.
REWARD_MULTIPLIERS = {5: 1.5, 4: 1, 3: 0.5}

# On a failure without "failure_effects", the rewards are lost and
# turned into a smaller penalty.
DEFAULT_FAILURE_MULTIPLIERS = {2: -0.5, 1: -0.75, 0: -1}

# How hard an option's "failure_effects" hit.
FAILURE_EFFECT_MULTIPLIERS = {2: 0.5, 1: 1, 0: 1.5}

# Where the character lives -> (description, rent and bills per day).
LIVING = {
    "parents": ("Living with parents", 0),
    "shared": ("Sharing a flat", 5),
    "own_place": ("Own place", 9),
}

# Money above this is slowly spent on treats and lifestyle (a share of it
# every day), so savings level off instead of growing forever.
LIFESTYLE_FREE_MONEY = 100
LIFESTYLE_SPENDING = 0.02

# Having a job is a little stressful every day.
WORK_STRESS_PER_DAY = 1

# Every day, these stats drift this fraction of the way back to normal.
DRIFT = {
    "happiness": (50, 0.15),
    "social": (50, 0.12),
    "intelligence": (50, 0.06),
    "stress": (30, 0.10),
}

HEALTH_RECOVERY_PER_DAY = 2
OLD_AGE_FROM = 75


# -----------------------------------
# SMALL HELPERS
# -----------------------------------

def format_modifier(amount):
    return f"+{amount}" if amount >= 0 else str(amount)


def is_good(stat, amount):
    """Is this change good for the character? (Less stress is good.)"""

    return amount < 0 if stat == "stress" else amount > 0


def scale(effects, multiplier):
    return {
        stat: int(amount * multiplier)
        for stat, amount in effects.items()
        if int(amount * multiplier) != 0
    }


def merge(*changes):
    total = {}

    for change in changes:
        for stat, amount in change.items():
            total[stat] = total.get(stat, 0) + amount

    return {stat: amount for stat, amount in total.items() if amount}


def resolve_sets(sets, character):
    """
    Turn an option's "sets" into final values. A string like "+5" or
    "-3" changes the current value instead (e.g. a raise in income).
    """

    final = {}

    for field, value in (sets or {}).items():
        if isinstance(value, str) and value[:1] in "+-":
            value = max(0, character[field] + int(value))

        final[field] = value

    return final


def money_cost(option):
    """The money an option costs up front (0 if it's free)."""

    return max(0, -option["effects"].get("money", 0))


def living_cost(character):
    return LIVING.get(character["living"], ("", 0))[1]


def max_health(age):
    """Health slowly stops recovering fully after 50."""

    return max(30, min(100, 100 - int((age - 50) * 1.5)))


# -----------------------------------
# CONDITIONS AND OPTIONS
# -----------------------------------

def unmet_conditions(conditions, character):
    """
    Readable reasons why conditions aren't met; empty if they are.

    {"money": {"min": 10}}            a range (min and/or max)
    {"living": "parents"}             an exact value
    {"living": ["shared", "own_place"]}  one of several values
    """

    reasons = []

    for field, rule in (conditions or {}).items():
        value = character[field]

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

    return reasons


def meets_conditions(conditions, character):
    return not unmet_conditions(conditions, character)


def option_blockers(option, character):
    """Why an option can't be picked right now; empty if it can."""

    reasons = unmet_conditions(option.get("conditions"), character)
    cost = money_cost(option)

    if cost and character["money"] < cost:
        reasons.append(f"costs {cost}, only {character['money']} money")

    return reasons


def available_options(event, character):
    """
    The options offered for this event given the character's state.

    The character doesn't change while a poll is open, so this returns
    the same list (and the same vote indexes) for the whole poll.
    """

    return [
        option for option in event["options"]
        if not option_blockers(option, character)
    ]


# -----------------------------------
# ROLL MODIFIERS
# -----------------------------------

def money_score(money):
    """Money's effect on a roll: being broke hurts, being rich helps."""

    if money < 0:
        return -3
    if money < 20:
        return -2
    if money < 50:
        return -1
    if money < 150:
        return 0
    if money < 300:
        return 1
    if money < 600:
        return 2
    return 3


def stat_score(stat, value):
    if stat == "money":
        return money_score(value)

    # Every 15 points away from 50 is worth 1 (so -3 to +3).
    return (value - 50) / 15


def roll_modifiers(option, character):
    """
    The bonuses and penalties added to the D20 for this option,
    as a list of (reason, amount).
    """

    modifiers = []

    # Stats relevant to this option, averaged.
    checks = option.get("checks", {})

    if checks:
        total = sum(
            stat_score(stat, character[stat]) * direction
            for stat, direction in checks.items()
        )
        skill = round(total / len(checks))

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


def can_happen(event, character, happened):
    """Same rules as event_blockers, but stops at the first one that fails."""

    return (
        event["min_age"] <= character["age"] <= event["max_age"]
        and not (event.get("once") and event["id"] in happened)
        and all(r in happened for r in event.get("requires", []))
        and meets_conditions(event.get("conditions"), character)
        and len(available_options(event, character)) >= 2
    )


def eligible_events(character, happened, recent_titles):
    """
    The events that could be picked today, and which rule produced the
    list: "normal", "allowing repeats" or "fallback".
    """

    possible = [
        event for event in EVENTS
        if can_happen(event, character, happened)
    ]

    fresh = [e for e in possible if e["title"] not in recent_titles]

    if fresh:
        return fresh, "normal"

    if possible:
        return possible, "allowing repeats"

    # Nothing fits: fall back to any ordinary event that still has
    # at least two options the character can pick.
    fallback = [
        event for event in EVENTS
        if not event.get("conditions")
        and not event.get("requires")
        and not event.get("once")
        and len(available_options(event, character)) >= 2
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
        return "Critical failure", CRITICAL_FAILURE

    if roll == 20:
        return "Critical success", CRITICAL_SUCCESS

    total = max(2, min(19, total))

    if total <= 5:
        return "Failure", FAILURE

    if total <= 9:
        return "Partial failure", PARTIAL_FAILURE

    if total <= 14:
        return "Mixed success", MIXED_SUCCESS

    return "Success", SUCCESS


def resolve_option(option, character, roll=None):
    """
    Roll the dice for an option and work out what happens, without
    changing anything. Pass roll to force a dice result.

    An option's effects are split in two:
    - costs (bad for you: money spent, stress, injuries) always happen;
    - rewards (good for you) depend on the roll. A success gives them,
      a failure takes them away, or applies "failure_effects" instead.
    """

    modifiers = roll_modifiers(option, character)
    modifier = total_modifier(modifiers)

    if roll is None:
        roll = random.randint(1, 20)

    total = roll + modifier
    outcome, level = calculate_outcome(roll, total)

    effects = option["effects"]
    rewards = {s: v for s, v in effects.items() if is_good(s, v)}
    costs = {s: v for s, v in effects.items() if not is_good(s, v)}

    if level >= MIXED_SUCCESS:
        multiplier = REWARD_MULTIPLIERS[level]
        roll_changes = scale(rewards, multiplier)
        sets = option.get("sets", {})
    elif "failure_effects" in option:
        multiplier = FAILURE_EFFECT_MULTIPLIERS[level]
        roll_changes = scale(option["failure_effects"], multiplier)
        sets = option.get("failure_sets", {})
    else:
        multiplier = DEFAULT_FAILURE_MULTIPLIERS[level]
        roll_changes = scale(rewards, multiplier)
        sets = option.get("failure_sets", {})

    sets = resolve_sets(sets, character)
    deadly = option.get("deadly") if level == CRITICAL_FAILURE else None

    return {
        "roll": roll,
        "modifiers": modifiers,
        "modifier": modifier,
        "modifier_capped": modifier != sum(a for _, a in modifiers),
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
        "deadly": deadly,
        "narrative": (
            option["success"] if level >= MIXED_SUCCESS
            else f"☠️ {deadly}." if deadly
            else option["failure"]
        ),
    }


# -----------------------------------
# DAILY LIFE
# -----------------------------------

def daily_upkeep(character):
    """
    What happens at the end of every day, besides the event, as a list
    of (reason, {stat: change}).
    """

    lines = []

    if character["income"]:
        lines.append(("Wages", {"money": character["income"]}))

    rent = living_cost(character)

    if rent:
        name = LIVING[character["living"]][0].lower()
        lines.append((f"Rent and bills ({name})", {"money": -rent}))

    money_after = character["money"] + character["income"] - rent

    if money_after > LIFESTYLE_FREE_MONEY:
        spending = int((money_after - LIFESTYLE_FREE_MONEY) * LIFESTYLE_SPENDING)

        if spending:
            lines.append(("Treats and lifestyle", {"money": -spending}))

    if money_after < 0:
        lines.append(("In debt", {"stress": 3, "happiness": -2}))

    if character["income"]:
        lines.append(("Work", {"stress": WORK_STRESS_PER_DAY}))

    health = character["health"]
    top = max_health(character["age"])

    if character["stress"] >= 80:
        lines.append(("Stress is taking its toll", {"health": -3}))
    elif character["happiness"] <= 10:
        lines.append(("Not looking after yourself", {"health": -2}))
    elif health < top:
        lines.append(("Rest and recovery", {
            "health": min(HEALTH_RECOVERY_PER_DAY, top - health)
        }))

    if health > top:
        lines.append(("Getting older", {"health": -1}))

    drift = {}

    for stat, (normal, rate) in DRIFT.items():
        change = int((normal - character[stat]) * rate)

        if change:
            drift[stat] = change

    if drift:
        lines.append(("Everyday life (stats settle back)", drift))

    return lines


def old_age_death_chance(age):
    """
    Daily chance of dying of old age. It's set per year of age (9% at
    75, 18% at 76, ...) and spread over that year's days, so it doesn't
    depend on how fast the character ages.
    """

    if age < OLD_AGE_FROM:
        return 0

    per_year = min(0.95, 0.09 * (age - OLD_AGE_FROM + 1))

    return 1 - (1 - per_year) ** (1 / database.DAYS_PER_YEAR)


def kill(cause):
    database.set_character(alive=0, cause_of_death=cause, health=0)


def play_day(event, option_index=None, votes=None, roll=None):
    """
    Play out one whole day and save everything: the chosen option's
    roll and effects, daily upkeep, death checks and the new day.

    option_index is the winning option (None when nobody voted).
    Returns a report of everything that happened, for display.
    """

    before = database.get_character()
    report = {
        "event": event,
        "before": before,
        "option": None,
        "result": None,
        "upkeep": [],
        "died": False,
        "cause": None,
        "birthday": False,
    }

    # 1. The community's decision.
    if option_index is not None:
        option = available_options(event, before)[option_index]
        result = resolve_option(option, before, roll=roll)

        database.update_character(result["effects"])

        if result["sets"]:
            database.set_character(**result["sets"])

        database.save_history(
            before["day"], event["id"], event["title"], option["label"],
            (votes or {}).get(option_index, 1),
            result["roll"], result["outcome"]
        )

        report["option"] = option
        report["result"] = result

        if result["deadly"]:
            kill(result["deadly"])
        elif database.get_character()["health"] <= 0:
            kill(
                f"Didn't survive \"{event['title']}\" "
                f"(the community chose: {option['label']})"
            )

    report["after_event"] = database.get_character()

    # 2. Daily upkeep: wages, rent, recovery, stats settling.
    if report["after_event"]["alive"]:
        upkeep = daily_upkeep(report["after_event"])
        report["upkeep"] = upkeep

        database.update_character(merge(*(c for _, c in upkeep)))

        character = database.get_character()

        if character["health"] <= 0:
            if character["stress"] >= 80:
                kill("Worn out by stress")
            else:
                kill("Their health finally gave out")

        elif random.random() < old_age_death_chance(character["age"]):
            kill("Died peacefully of old age")

    # 3. A new day (only for the living).
    character = database.get_character()

    if character["alive"]:
        database.advance_day()
        after = database.get_character()
        report["birthday"] = after["age"] != before["age"]
    else:
        after = character
        report["died"] = True
        report["cause"] = character["cause_of_death"]

    report["after"] = after

    return report
