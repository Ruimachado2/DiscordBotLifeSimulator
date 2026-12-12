"""
The game rules, with no Discord code.

Both the Discord bot (game.py) and the offline tester (playtest.py) use
these functions, so testing offline exercises exactly the same logic the
players get. The whole day is played by play_day(); everything else is
the pieces it is made of.
"""

import json
import random
import re
from collections import Counter
from datetime import date, datetime

import database
import flavour
from achievements import ACHIEVEMENTS, ACHIEVEMENTS_BY_ID
from events import EVENTS, get_event
from forms import FORMS
from traits import TRAITS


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

# Relationships. Three character fields that cards change with "sets"
# and check in "conditions", like "living":
#   partner   "single", "dating" or "married"   {"partner": "dating"}
#   children  how many                           {"children": "+1"}
#   pets      how many                           {"pets": "-1"}
# Partner status -> (description, daily effects).
PARTNER = {
    "single": ("Single", {}),
    "dating": ("Dating", {"happiness": 1, "money": -1}),
    "married": ("Married", {"happiness": 1}),
}

# Children cost money and stress (per child, stress at most
# CHILD_STRESS_MAX a day) and bring joy, until the character reaches
# CHILDREN_LEAVE_HOME_AT; after that the grown-up kids just visit.
CHILD_MONEY_PER_DAY = -1
CHILD_STRESS_PER_DAY = 1
CHILD_STRESS_MAX = 2
CHILDREN_JOY = {"happiness": 1}
CHILDREN_LEAVE_HOME_AT = 55
GROWN_UP_CHILDREN = {"happiness": 1}

# Pets cost a little each and make every day nicer.
PET_MONEY_PER_DAY = -1
PETS_JOY = {"stress": -1}

# Money above this is slowly spent on treats and lifestyle (a share of it
# every day), so savings level off instead of growing forever.
LIFESTYLE_FREE_MONEY = 100
LIFESTYLE_SPENDING = 0.02

# Having a job is a little stressful every day.
WORK_STRESS_PER_DAY = 1

# Every day, these stats drift back towards normal: (normal, rate).
# The pull is gentler close to normal (see drift_change): a stat a little
# off normal barely moves, so the community's choices last, while one
# far off drifts at the full rate, so nothing sticks at the extremes.
DRIFT = {
    "happiness": (50, 0.15),
    "social": (50, 0.12),
    "intelligence": (50, 0.06),
    "stress": (30, 0.10),
}

# From this distance on, a stat drifts at its full rate; closer, slower.
DRIFT_DISTANCE = 25

# Intelligence at work: wages go up (or down) by this share for every
# point of intelligence away from 50, once it's at least
# SMART_WORK_THRESHOLD away. Intelligence 80 earns 30% more.
SMART_WORK_PER_POINT = 0.01
SMART_WORK_THRESHOLD = 15

# Social: good friends soften bad days, and loneliness wears you down.
FRIENDS_FROM = 70            # social at or above this...
FRIENDS_HELP_WHEN = {"happiness": 35, "stress": 60}   # ...on a bad day
FRIENDS_HELP = {"happiness": 2, "stress": -2}
LONELY_BELOW = 25
LONELY = {"happiness": -1}

HEALTH_RECOVERY_PER_DAY = 2
OLD_AGE_FROM = 75

# Life stages, in order: (id, name, first age, days per year of age,
# money scale). Cards list the stages they happen in ("stages"), each
# stage ages at its own speed (a whole life is about 430 days), and
# money effects given as sizes are multiplied by the money scale.
STAGES = [
    ("teen", "Teen", 16, 14, 1.0),
    ("young_adult", "Young adult", 18, 10, 1.0),
    ("adult", "Adult", 25, 7, 1.5),
    ("senior", "Senior", 65, 5, 1.5),
]
STAGE_IDS = [stage[0] for stage in STAGES]

# What effect sizes on cards are worth. "+M" happiness is +7, "-S" money
# is -10 (times the stage's money scale). A plain number on a card is
# used exactly as written, for the odd special case.
EFFECT_SIZES = {"XS": 3, "S": 5, "M": 7, "L": 10, "XL": 15, "XXL": 25}
MONEY_SIZES = {"XS": 5, "S": 10, "M": 15, "L": 25, "XL": 50, "XXL": 100}

# Option difficulty -> (name, roll bonus, reward multiplier). Hard options
# are less likely to work but pay out more; easy ones are the reverse.
DIFFICULTY = {
    "easy": ("Easy", 3, 0.75),
    "normal": ("Normal", 0, 1),
    "hard": ("Hard", -3, 1.5),
}

# Voting. A decision every voter agrees on (with at least this many
# voters) gets a bonus; a close split (the runner-up has at least
# TORN_RATIO of the winner's votes, or a tie) gets a penalty.
UNANIMOUS_MIN_VOTERS = 3
UNANIMOUS_BONUS = 1
TORN_RATIO = 0.8
TORN_PENALTY = -1

# Turnout streak: days in a row with at least STREAK_MIN_VOTERS voters.
# From STREAK_DAYS in a row, every roll gets STREAK_BONUS.
STREAK_MIN_VOTERS = 3
STREAK_DAYS = 3
STREAK_BONUS = 1

# Some polls get an extra option: let fate pick one of the others at
# random, with a bonus to the roll.
FATE_CHANCE = 0.25
FATE_BONUS = 2
FATE_OPTION = {
    "fate": True,
    "label": "Let fate decide",
    "description": "A random option from above, with fate's blessing "
                   f"(+{FATE_BONUS} to the roll).",
    "success": "",
    "failure": "",
    "effects": {},
}

# Community tokens: one for every TOKEN_EVERY days of turnout streak, up
# to TOKENS_MAX. A token can veto an event, or reroll a failed roll.
TOKEN_EVERY = 5
TOKENS_MAX = 3
VETO_OPTION = {
    "veto": True,
    "label": "Veto this event",
    "description": "Spend a community token to throw this event away. "
                   "A new one is drawn straight away.",
    "success": "",
    "failure": "",
    "effects": {},
}

# Each outcome level's name and the option field holding its text.
# "success" and "failure" are the high ones; a natural 20 or 1 is
# extreme.
OUTCOME_NAMES = {
    CRITICAL_FAILURE: "Extreme failure",
    FAILURE: "High failure",
    PARTIAL_FAILURE: "Mild failure",
    MIXED_SUCCESS: "Mild success",
    SUCCESS: "High success",
    CRITICAL_SUCCESS: "Extreme success",
}
OUTCOME_TEXTS = {
    CRITICAL_FAILURE: "critical_failure",
    FAILURE: "failure",
    PARTIAL_FAILURE: "mild_failure",
    MIXED_SUCCESS: "mild_success",
    SUCCESS: "success",
    CRITICAL_SUCCESS: "critical_success",
}

# The real date, for seasons and date omens. The offline tester sets it
# so a run can be replayed on another day; None means today.
TODAY = None

# The life score: points per day lived, per achievement, and per this
# much money left at the end.
SCORE_PER_DAY = 1
SCORE_PER_ACHIEVEMENT = 25
SCORE_MONEY_PER_POINT = 20

# What the next character inherits: an heirloom (a trait from traits.py),
# picked by the stat the last character ended with the most of, and a
# share of their money (up to a limit).
HEIRLOOMS = {
    "intelligence": "heirloom_encyclopaedia",
    "social": "heirloom_address_book",
    "health": "heirloom_running_shoes",
    "happiness": "heirloom_photo_album",
}
INHERITANCE_SHARE = 0.25
INHERITANCE_MAX = 250
STARTING_MONEY = 50

# A follow-up that can't happen on its day (wrong stage, conditions not
# met) keeps waiting this many days, then is forgotten.
FOLLOWUP_GRACE_DAYS = 7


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


# -----------------------------------
# LIFE STAGES
# -----------------------------------

def stage_of(age):
    """The life stage (id, name, first age, days per year, money scale)."""

    current = STAGES[0]

    for stage in STAGES:
        if age >= stage[2]:
            current = stage

    return current


def days_per_year(age):
    return stage_of(age)[3]


def stage_name(age):
    return stage_of(age)[1]


def ageing_text():
    """How fast each stage ages, e.g. for log headers."""

    return ", ".join(
        f"{name} {days} days/year" for _, name, _, days, _ in STAGES
    )


def form_of(character):
    return FORMS.get(character.get("form", "human"), FORMS["human"])


def fits_form(event, character):
    """
    Can the event happen in the character's current form? Events that
    list "forms" happen only in those. Others happen in any form except
    one marked own_events_only (the frog).
    """

    form = character.get("form", "human")

    if "forms" in event:
        return form in event["forms"]

    return not FORMS[form].get("own_events_only")


def fits_age(event, age):
    """Is the character in one of the event's stages (and age limits)?"""

    stages = event.get("stages")

    if stages and stage_of(age)[0] not in stages:
        return False

    return event.get("min_age", 0) <= age <= event.get("max_age", 999)


# -----------------------------------
# EFFECTS, SIZES AND FLAGS
# -----------------------------------

def effect_amount(stat, value, character):
    """One card effect ("+M", "-S", or a plain number) as a number."""

    if not isinstance(value, str):
        return int(value)

    sign = -1 if value.startswith("-") else 1
    size = value.lstrip("+-")

    if stat == "money":
        return sign * round(MONEY_SIZES[size] * stage_of(character["age"])[4])

    return sign * EFFECT_SIZES[size]


def resolve_effects(effects, character):
    """A card's effects dict with every size turned into a number."""

    return {
        stat: effect_amount(stat, value, character)
        for stat, value in (effects or {}).items()
    }


def apply_flag_changes(flags, changes):
    """
    The character's flags after changes like ["famous", "-has_cat"]
    (a name adds the flag, "-name" removes it).
    """

    result = set(flags)

    for change in changes:
        if change.startswith("-"):
            result.discard(change[1:])
        else:
            result.add(change)

    return sorted(result)


def resolve_sets(sets, character):
    """
    Turn an option's "sets" into final values. A string like "+5" or
    "-3" changes the current value instead (e.g. a raise in income).
    Flag changes are left as they are (see apply_flag_changes).
    """

    final = {}

    for field, value in (sets or {}).items():
        if field == "flags":
            final[field] = list(value)
            continue

        if isinstance(value, str) and value[:1] in "+-":
            value = max(0, character[field] + int(value))

        final[field] = value

    return final


def traits_of(character):
    """The character's traits as (flag, trait) pairs."""

    return [(f, TRAITS[f]) for f in character.get("flags", []) if f in TRAITS]


def difficulty_of(option):
    return DIFFICULTY[option.get("difficulty", "normal")]


def money_cost(option, character):
    """The money an option costs up front (0 if it's free)."""

    money = option["effects"].get("money", 0)

    return max(0, -effect_amount("money", money, character))


def living_cost(character):
    return LIVING.get(character["living"], ("", 0))[1]


def max_health(age, form="human"):
    """Health slowly stops recovering fully after 50 (not if ageless)."""

    if FORMS[form].get("ageless"):
        return 100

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
    {"flags": ["abducted", "-famous"]}   has / hasn't these flags
    """

    reasons = []

    for field, rule in (conditions or {}).items():
        if field == "flags":
            # {"flags": ["abducted", "-famous"]}: needs abducted, not famous.
            have = set(character.get("flags", []))

            for flag in rule:
                if flag.startswith("-") and flag[1:] in have:
                    reasons.append(f"has flag {flag[1:]}")
                elif not flag.startswith("-") and flag not in have:
                    reasons.append(f"needs flag {flag}")

            continue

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
    cost = money_cost(option, character)

    if cost and character["money"] < cost:
        reasons.append(f"costs {cost}, only {character['money']} money")

    return reasons


def real_options(event, character):
    """The event's own options the character can pick right now."""

    return [
        option for option in event["options"]
        if not option_blockers(option, character)
    ]


def fate_offered(event, character):
    """
    Does today's poll get a "Let fate decide" option? Decided from the
    life's fate seed, the day and the event, so it's the same every time
    it's asked during a poll (and in a replay).
    """

    draw = random.Random(
        f"{character.get('fate_seed', 0)}:{character['day']}:{event['id']}"
    ).random()

    return draw < FATE_CHANCE


def available_options(event, character):
    """
    The options offered in the poll: the event's own options the
    character can pick, plus sometimes "Let fate decide" at the end.

    The character doesn't change while a poll is open, so this returns
    the same list (and the same vote indexes) for the whole poll.
    """

    options = real_options(event, character)

    if (len(options) >= 2 and not event.get("no_vote")
            and fate_offered(event, character)):
        options.append(FATE_OPTION)

    # With a community token, the event can be vetoed.
    if (character.get("tokens") and not event.get("no_vote")
            and not event.get("no_tokens")):
        options.append(VETO_OPTION)

    return options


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

    # The character's form (werewolves are strong, vampires charming...).
    form = form_of(character)
    form_bonus = sum(
        amount for stat, amount in form.get("checks", {}).items()
        if stat in checks
    )

    if form_bonus:
        modifiers.append((form["name"], form_bonus))

    # Traits that help with the stats being checked.
    for _, trait in traits_of(character):
        bonus = sum(
            amount for stat, amount in trait.get("checks", {}).items()
            if stat in checks
        )

        if bonus:
            modifiers.append((trait["name"], bonus))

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


def option_modifier(option, character, extra=()):
    """
    Everything added to the D20 for this option: the character's state
    and any extra modifiers such as an omen (capped at MAX_MODIFIER),
    plus the option's difficulty.
    """

    state = total_modifier(roll_modifiers(option, character) + list(extra))

    return state + difficulty_of(option)[1]


def success_chance(modifier):
    """
    The chance (in %) that a roll with this modifier is at least a mixed
    success: a natural 20 always is, a natural 1 never, and otherwise the
    roll plus the modifier must reach 10.
    """

    wins = 1 + sum(1 for roll in range(2, 20) if roll + modifier >= 10)
    return wins * 5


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

    if not fits_age(event, character["age"]):
        allowed = "/".join(event.get("stages") or STAGE_IDS)
        reasons.append(
            f"age {character['age']} ({stage_of(character['age'])[0]}) "
            f"not in {allowed}"
            + (f" ages {event.get('min_age', '')}-{event.get('max_age', '')}"
               if "min_age" in event or "max_age" in event else "")
        )

    if not fits_form(event, character):
        reasons.append(f"not for a {character['form']}")

    reasons += unmet_conditions(event.get("conditions"), character)

    options = len(real_options(event, character))

    if options < 2:
        reasons.append(f"only {options} option(s) available")

    if event.get("once") and event["id"] in happened:
        reasons.append("already happened (once)")

    return reasons


def can_happen(event, character, happened):
    """Same rules as event_blockers, but stops at the first one that fails."""

    return (
        fits_age(event, character["age"])
        and fits_form(event, character)
        and not (event.get("once") and event["id"] in happened)
        and meets_conditions(event.get("conditions"), character)
        and len(real_options(event, character)) >= 2
    )


def due_followup(character, happened, scheduled):
    """The first scheduled follow-up that is due and can happen, if any."""

    for event_id, day in scheduled:
        if day > character["day"]:
            break

        event = get_event(event_id)

        if event and can_happen(event, character, happened):
            return event

    return None


def eligible_events(character, happened, recent_titles, scheduled=()):
    """
    The events that could be picked today, and which rule produced the
    list: "follow-up", "normal", "allowing repeats" or "fallback".
    A follow-up that is due always comes first.
    """

    followup = due_followup(character, happened, scheduled)

    if followup:
        return [followup], "follow-up"

    possible = [
        event for event in EVENTS
        if not event.get("followup_only")
        and can_happen(event, character, happened)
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
        and fits_form(event, character)
        and not event.get("followup_only")
        and not event.get("once")
        and len(real_options(event, character)) >= 2
    ]

    return fallback, "fallback"


def days_in_form(character):
    """How many days the character has been in their current form."""

    return character["day"] - character.get("form_day", 1)


def event_weight(event, character):
    """
    How likely an event is to be drawn. "weight_grows" adds weight for
    every 10 days in the current form: vampire hunters close in.
    """

    weight = event.get("weight", 1)

    if "weight_grows" in event:
        weight += event["weight_grows"] * days_in_form(character) / 10

    season = current_season()

    if season:
        weight *= season["categories"].get(event.get("category"), 1)

    return weight


def choose_event(character=None, exclude=()):
    """Draw today's event. exclude: ids not to draw (vetoed today)."""

    if character is None:
        character = database.get_character()

    eligible, _ = eligible_events(
        character, past_event_ids(), recent_event_titles(),
        database.get_scheduled()
    )
    eligible = [e for e in eligible if e["id"] not in exclude] or eligible

    weights = [event_weight(event, character) for event in eligible]

    return random.choices(eligible, weights=weights)[0]


# -----------------------------------
# VOTES, DICE AND EFFECTS
# -----------------------------------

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

    sets = resolve_sets(
        option.get("sets" if succeeded else "failure_sets"), character
    )
    flag_changes = sets.pop("flags", [])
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


# -----------------------------------
# DATES: SEASONS AND OMENS
# -----------------------------------

def today():
    return TODAY or date.today()


def current_season(day=None):
    """The season of the real-world date (see flavour.py), or None."""

    day = day or today()
    return next((s for s in flavour.SEASONS if s["when"](day)), None)


def omen_for(character, day=None):
    """
    Today's omen, or None. Special dates always have theirs; otherwise
    it's drawn from the life's fate seed and the day, so it's the same
    every time it's asked (and in a replay).
    """

    day = day or today()

    for (month, date_day, weekday), omen in flavour.DATE_OMENS:
        if ((month is None or day.month == month)
                and (date_day is None or day.day == date_day)
                and (weekday is None or day.weekday() == weekday)):
            return omen

    draw = random.Random(f"{character.get('fate_seed', 0)}:omen:"
                         f"{character['day']}")

    if draw.random() < flavour.OMEN_CHANCE:
        return draw.choice(flavour.OMENS)

    return None


def omen_by_id(omen_id):
    every = flavour.OMENS + [omen for _, omen in flavour.DATE_OMENS]
    return next((omen for omen in every if omen["id"] == omen_id), None)


def omen_modifiers(omen):
    if not omen:
        return []
    return [(f"{omen['emoji']} {omen['name']}", omen["modifier"])]


# -----------------------------------
# NAMES IN CARD TEXT
# -----------------------------------

TEXT_FIELDS = ("label", "description", "success", "failure",
               "mild_success", "mild_failure",
               "critical_success", "critical_failure", "deadly")
PLACEHOLDER = re.compile(r"\{(\w+)\}")


def names_of(character):
    return json.loads(character.get("names") or "{}")


def _new_name(pool, taken):
    free = [name for name in pool if name not in taken] or pool
    return random.choice(free)


def sync_names(character=None):
    """
    Give names to people and pets who just joined the character's life,
    and forget those who left. Saves and returns the names.
    """

    if character is None:
        character = database.get_character()

    names = names_of(character)
    old = json.dumps(names, sort_keys=True)
    taken = {names.get("self"), names.get("partner"), names.get("friend"),
             *names.get("children", [])}

    if not names.get("self"):
        names["self"] = _new_name(flavour.PEOPLE_NAMES, taken)

    if character["partner"] == "single":
        names.pop("partner", None)
    elif not names.get("partner"):
        names["partner"] = _new_name(flavour.PEOPLE_NAMES, taken)

    if "best_friend" in character["flags"]:
        if not names.get("friend"):
            names["friend"] = _new_name(flavour.PEOPLE_NAMES, taken)
    else:
        names.pop("friend", None)

    for key, count, pool in (("children", character["children"],
                              flavour.PEOPLE_NAMES),
                             ("pets", character["pets"], flavour.PET_NAMES)):
        group = names.get(key, [])[:max(0, count)]

        while len(group) < count:
            group.append(_new_name(pool, taken | set(group)))
            taken.add(group[-1])

        names[key] = group

    if json.dumps(names, sort_keys=True) != old:
        database.set_character(names=json.dumps(names))

    return names


def name_values(character):
    """What each placeholder becomes for this character right now."""

    names = names_of(character)
    values = {
        "name": character.get("life_name") or names.get("self"),
        "partner": names.get("partner")
        if character["partner"] != "single" else None,
        "child": (names.get("children") or [None])[0],
        "pet": (names.get("pets") or [None])[0],
        "friend": names.get("friend")
        if "best_friend" in character["flags"] else None,
    }

    return {key: value or flavour.NAME_FALLBACKS[key]
            for key, value in values.items()}


def fill_text(text, values):
    return PLACEHOLDER.sub(
        lambda m: str(values.get(m.group(1), m.group(0))), text
    )


def personalise(event, character):
    """
    A copy of the event with {partner}, {pet}... filled in with this
    character's names. Safe to call more than once.
    """

    values = name_values(character)
    copy = dict(event)
    copy["title"] = fill_text(event["title"], values)
    copy["description"] = fill_text(event["description"], values)
    copy["options"] = []

    for option in event["options"]:
        option = dict(option)

        for field in TEXT_FIELDS:
            if isinstance(option.get(field), str):
                option[field] = fill_text(option[field], values)

        copy["options"].append(option)

    return copy


# -----------------------------------
# EPITAPHS AND VOTER AWARDS
# -----------------------------------

def epitaph_options(character, life):
    """
    The epitaphs the community chooses between when a life ends: up to
    two that fit this life, the rest from the ones that fit anyone.
    """

    draw = random.Random(f"{character.get('fate_seed', 0)}:epitaph")
    fitting = [text for test, text in flavour.EPITAPHS
               if test(character, life)]
    draw.shuffle(fitting)
    generic = list(flavour.GENERIC_EPITAPHS)
    draw.shuffle(generic)

    picked = fitting[:flavour.EPITAPH_CHOICES - 1]
    picked += [t for t in generic if t not in picked][
        :flavour.EPITAPH_CHOICES - len(picked)]

    values = name_values(character)
    values.update(age=character["age"], children=character["children"],
                  pets=character["pets"])

    return [fill_text(text, values) for text in picked]


def credit_voters(user_votes, options, winner, result):
    """
    What each voter gets credited with for a day's poll, as
    {user_id: {stat: amount}}: voting at all, backing the winner,
    voting for a deadly option or fate, and being behind a natural 20
    (lucky) or a natural 1 (jinxed).
    """

    credits = {}

    for user_id, index in user_votes.items():
        if index >= len(options):
            continue

        option = options[index]
        won = index == winner
        roll = result["roll"] if (won and result) else None
        credits[user_id] = {
            "days": 1,
            "backed_winner": int(won),
            "deadly": int(bool(option.get("deadly"))),
            "fate": int(bool(option.get("fate"))),
            "lucky": int(roll == 20),
            "jinxed": int(roll == 1),
        }

    return credits


# (stat, emoji and title, how it's described, needs at least)
VOTER_AWARDS = [
    ("backed_winner", "🎯 Most influential", "backed the winning option {n} times", 1),
    ("days", "🗳️ Most dedicated", "voted on {n} days", 1),
    ("deadly", "😈 Agent of chaos", "voted for {n} deadly options", 1),
    ("lucky", "🍀 Lucky charm", "was behind {n} natural 20s", 1),
    ("jinxed", "💀 Jinx", "was behind {n} natural 1s", 1),
    ("fate", "🎲 Fate's favourite", "let fate decide {n} times", 2),
]


def voter_awards(stats):
    """
    The end-of-life awards from each voter's stats in this life, as
    [(title, name, description)]. A tie goes to whoever voted on more days.
    """

    awards = []

    for stat, title, text, minimum in VOTER_AWARDS:
        best = max(stats, key=lambda row: (row[stat], row["days"]),
                   default=None)

        if best and best[stat] >= minimum:
            awards.append((title, best["name"] or "Someone",
                           text.format(n=best[stat])))

    return awards


# -----------------------------------
# DAILY LIFE
# -----------------------------------

def drift_change(value, normal, rate):
    """Today's pull back towards normal (rounded towards no change)."""

    distance = normal - value

    gentleness = min(1, abs(distance) / DRIFT_DISTANCE)

    return int(distance * rate * gentleness)


def smart_work_bonus(character):
    """Extra (or lost) wages from intelligence; 0 without a job."""

    away = character["intelligence"] - 50

    if not character["income"] or abs(away) < SMART_WORK_THRESHOLD:
        return 0

    return round(character["income"] * away * SMART_WORK_PER_POINT)


def family_upkeep(character):
    """The daily effects of a partner, children and pets."""

    lines = []
    effects = PARTNER.get(character["partner"], ("", {}))[1]

    if effects:
        lines.append(("Married life" if character["partner"] == "married"
                      else "Dating", dict(effects)))

    kids = character["children"]

    if kids and character["age"] < CHILDREN_LEAVE_HOME_AT:
        lines.append(("Raising the kids" if kids > 1 else "Raising your kid", merge(
            {"money": CHILD_MONEY_PER_DAY * kids,
             "stress": min(CHILD_STRESS_MAX, CHILD_STRESS_PER_DAY * kids)},
            CHILDREN_JOY,
        )))
    elif kids:
        lines.append(("The grown-up kids visit", dict(GROWN_UP_CHILDREN)))

    if character["pets"]:
        lines.append(("Pets", merge(
            {"money": PET_MONEY_PER_DAY * character["pets"]}, PETS_JOY
        )))

    return lines


def family_text(character):
    """
    e.g. "Married (Sam), 2 children (Remy, Lou), 1 pet (Toast)"
    (empty for a single with no kids or pets).
    """

    names = names_of(character)
    parts = []

    if character["partner"] != "single":
        partner = PARTNER[character["partner"]][0]
        parts.append(partner + (f" ({names['partner']})"
                                if names.get("partner") else ""))

    for field, word in (("children", "child"), ("pets", "pet")):
        count = character[field]

        if count:
            plural = ("children" if word == "child" else "pets")
            text = f"{count} {word if count == 1 else plural}"
            who = names.get(field, [])[:count]
            parts.append(text + (f" ({', '.join(who)})" if who else ""))

    return ", ".join(parts)


def daily_upkeep(character):
    """
    What happens at the end of every day, besides the event, as a list
    of (reason, {stat: change}).
    """

    lines = []
    form = form_of(character)

    if form.get("daily"):
        lines.append((f"Life as a {form['name'].lower()}", dict(form["daily"])))

    if form.get("no_money"):
        # No job, no rent, no shopping: skip straight to health.
        return lines + family_upkeep(character) + health_upkeep(character)

    if character["income"]:
        lines.append(("Wages", {"money": character["income"]}))

    work_bonus = smart_work_bonus(character)

    if work_bonus > 0:
        lines.append(("Clever at work", {"money": work_bonus}))
    elif work_bonus < 0:
        lines.append(("Struggling at work", {"money": work_bonus}))

    rent = living_cost(character)

    if rent:
        name = LIVING[character["living"]][0].lower()
        lines.append((f"Rent and bills ({name})", {"money": -rent}))

    money_after = character["money"] + character["income"] + work_bonus - rent

    if money_after > LIFESTYLE_FREE_MONEY:
        spending = int((money_after - LIFESTYLE_FREE_MONEY) * LIFESTYLE_SPENDING)

        if spending:
            lines.append(("Treats and lifestyle", {"money": -spending}))

    if money_after < 0:
        lines.append(("In debt", {"stress": 3, "happiness": -2}))

    if character["income"]:
        lines.append(("Work", {"stress": WORK_STRESS_PER_DAY}))

    lines += family_upkeep(character)
    lines += health_upkeep(character)
    return lines


def health_upkeep(character):
    """Health and the stats settling back, at the end of each day."""

    lines = []
    health = character["health"]
    top = max_health(character["age"], character["form"])
    healing = not form_of(character).get("no_healing")

    if character["stress"] >= 80:
        lines.append(("Stress is taking its toll", {"health": -3}))
    elif character["happiness"] <= 10:
        lines.append(("Not looking after yourself", {"health": -2}))
    elif health < top and healing:
        recovery = form_of(character).get("healing", HEALTH_RECOVERY_PER_DAY)
        lines.append(("Rest and recovery", {
            "health": min(recovery, top - health)
        }))

    if health > top:
        lines.append(("Getting older", {"health": -1}))

    if character["social"] >= FRIENDS_FROM and (
        character["happiness"] <= FRIENDS_HELP_WHEN["happiness"]
        or character["stress"] >= FRIENDS_HELP_WHEN["stress"]
    ):
        lines.append(("Friends cheer you up", dict(FRIENDS_HELP)))
    elif character["social"] < LONELY_BELOW:
        lines.append(("Lonely", dict(LONELY)))

    drift = {}

    for stat, (normal, rate) in DRIFT.items():
        change = drift_change(character[stat], normal, rate)

        if change:
            drift[stat] = change

    if drift:
        lines.append(("Everyday life (stats settle back)", drift))

    return lines


def old_age_death_chance(age, form="human"):
    """
    Daily chance of dying of old age. It's set per year of age (9% at
    75, 18% at 76, ...) and spread over that year's days, so it doesn't
    depend on how fast the character ages.
    """

    if age < OLD_AGE_FROM or FORMS[form].get("ageless"):
        return 0

    per_year = min(0.95, 0.09 * (age - OLD_AGE_FROM + 1))

    return 1 - (1 - per_year) ** (1 / days_per_year(age))


def kill(cause):
    database.set_character(alive=0, cause_of_death=cause, health=0)


# -----------------------------------
# ACHIEVEMENTS, SCORE AND PAST LIVES
# -----------------------------------

def life_summary(character, died):
    """What achievements are checked against (see achievements.py)."""

    history = database.get_life_history()
    categories = Counter()
    young_categories = Counter()
    unanimous_run = run = 0

    for row in history:
        event = get_event(row["event_id"])

        if event:
            categories[event["category"]] += 1

            if row["age"] is not None and row["age"] < 25:
                young_categories[event["category"]] += 1

        agreed = ((row["voters"] or 0) >= UNANIMOUS_MIN_VOTERS
                  and row["votes"] == row["voters"])
        run = run + 1 if agreed else 0
        unanimous_run = max(unanimous_run, run)

    dice = [row["dice"] for row in history]

    def most_in_five(number):
        return max(
            (dice[i:i + 5].count(number) for i in range(len(dice))),
            default=0
        )

    return {
        "character": character,
        "died": died,
        "days": character["day"],
        "natural_20s": sum(row["dice"] == 20 for row in history),
        "natural_1s": sum(row["dice"] == 1 for row in history),
        "unanimous": sum(
            1 for row in history
            if (row["voters"] or 0) >= UNANIMOUS_MIN_VOTERS
            and row["votes"] == row["voters"]
        ),
        "fate": sum(1 for row in history if row["fate"]),
        "categories": categories,
        "young_categories": young_categories,
        "all_categories": len({event["category"] for event in EVENTS}),
        "hot_streak": most_in_five(20),
        "cold_streak": most_in_five(1),
        "unanimous_run": unanimous_run,
    }


def check_achievements(character, died):
    """Unlock and return the achievements newly earned today."""

    unlocked = set(database.get_unlocked())
    life = life_summary(character, died)
    new = []

    for achievement in ACHIEVEMENTS:
        if achievement["id"] not in unlocked and achievement["check"](life):
            database.unlock(achievement["id"], character["day"])
            new.append(achievement)

    return new


def life_score(character, achievements):
    return (
        character["day"] * SCORE_PER_DAY
        + len(achievements) * SCORE_PER_ACHIEVEMENT
        + max(0, character["money"]) // SCORE_MONEY_PER_POINT
    )


def heirloom_for(character):
    """The heirloom flag the next character gets from this one."""

    best = max(HEIRLOOMS, key=lambda stat: character[stat])
    return HEIRLOOMS[best]


def inheritance_for(character):
    return min(INHERITANCE_MAX,
               int(max(0, character["money"]) * INHERITANCE_SHARE))


def record_life(character):
    """Add the life that just ended to the hall of past lives."""

    achievements = database.get_unlocked()
    life = {
        "life": character["life"],
        "age": character["age"],
        "days": character["day"],
        "cause": character["cause_of_death"],
        "score": life_score(character, achievements),
        "achievements": achievements,
        "heirloom": heirloom_for(character),
        "inheritance": inheritance_for(character),
        "ended": datetime.now().strftime("%Y-%m-%d"),
        "name": character["life_name"],
        "image": character["life_image"],
    }

    database.record_life(**life)

    return life


def life_name(character):
    """The name the admin gave this life, or "Life #3"."""

    return character.get("life_name") or f"Life #{character['life']}"


def new_life(inherit=True):
    """
    Start a new character. If the previous character died (and their
    life was recorded), the new one inherits their heirloom and a share
    of their money, unless inherit is False (simulations use that so
    every life is independent and can be replayed on its own).

    Returns the legacy received as {"from_life", "heirloom",
    "inheritance"}, or None.
    """

    previous = database.get_character()
    last = next(iter(database.get_lives(order="newest", limit=1)), None)

    database.reset_game()
    database.set_character(
        life=(last["id"] + 1) if last else 1,
        fate_seed=random.randrange(1_000_000_000),
    )
    sync_names()

    if not (inherit and last and not previous["alive"]
            and previous["life"] == last["id"]):
        return None

    database.set_character(
        flags=[last["heirloom"]],
        money=STARTING_MONEY + last["inheritance"],
    )

    return {
        "from_life": last["id"],
        "heirloom": last["heirloom"],
        "inheritance": last["inheritance"],
    }


def play_day(event, option_index=None, votes=None, roll=None,
             omen="auto", lucky=False):
    """
    Play out one whole day and save everything: the chosen option's
    roll and effects, daily upkeep, death checks and the new day.

    option_index is the winning option (None when nobody voted).
    votes is {option_index: count} from the poll; leave it out when there
    was no real poll (offline picks), and the voting rules (agreement,
    split, turnout streak) don't apply.
    omen is today's omen ("auto" works it out; None for no omen).
    lucky: the community armed a token to reroll a failed roll.

    If the community vetoed the event, nothing else happens: a token is
    spent and report["vetoed"] is True, and the day doesn't move on.
    Returns a report of everything that happened, for display.
    """

    before = database.get_character()
    event = personalise(event, before)

    if omen == "auto":
        omen = omen_for(before)

    report = {
        "event": event,
        "before": before,
        "option": None,
        "result": None,
        "upkeep": [],
        "died": False,
        "cause": None,
        "birthday": False,
        "flag_changes": [],
        "scheduled": [],
        "chosen": None,
        "fate": False,
        "voters": None,
        "streak": before["vote_streak"],
        "achievements": [],
        "life": None,
        "form_change": None,
        "no_vote": bool(event.get("no_vote")),
        "omen": omen,
        "vetoed": False,
        "token_earned": False,
        "lucky": None,
        "epitaphs": None,
    }

    # A veto throws the event away: nothing else happens today.
    if (option_index is not None
            and available_options(event, before)[option_index].get("veto")):
        database.set_character(tokens=before["tokens"] - 1)
        report["vetoed"] = True
        report["after_event"] = report["after"] = database.get_character()
        return report

    # The turnout streak counts days with enough voters, and every
    # TOKEN_EVERY days of it earn the community a token.
    extra = omen_modifiers(omen)

    if votes is not None:
        voters = sum(votes.values())
        streak = before["vote_streak"] + 1 if voters >= STREAK_MIN_VOTERS else 0
        database.set_character(vote_streak=streak)
        report["voters"] = voters
        report["streak"] = streak

        if (streak and streak % TOKEN_EVERY == 0
                and before["tokens"] < TOKENS_MAX):
            database.set_character(tokens=before["tokens"] + 1)
            report["token_earned"] = True

        if option_index is not None:
            extra += vote_modifiers(votes, option_index, streak)

    # 1. The community's decision.
    if option_index is not None:
        chosen = available_options(event, before)[option_index]
        option = chosen

        if chosen.get("fate"):
            option = random.choice(real_options(event, before))
            extra.append(("Fate's blessing", FATE_BONUS))
            report["fate"] = True

        report["chosen"] = chosen
        result = resolve_option(option, before, roll=roll,
                                extra_modifiers=extra)

        # A lucky token rerolls a failure (the better roll counts). Only
        # tokens the community had when the poll opened can be used.
        tokens = database.get_character()["tokens"]

        if (lucky and before["tokens"] and not event.get("no_tokens")
                and result["level"] < MIXED_SUCCESS):
            second = resolve_option(option, before, extra_modifiers=extra)
            database.set_character(tokens=tokens - 1)
            report["lucky"] = (result["roll"], second["roll"])

            if second["level"] > result["level"]:
                result = second

        database.update_character(result["effects"])

        if result["sets"]:
            database.set_character(**result["sets"])

        # The event's own "sets" (flags, ...) happen whatever was chosen.
        event_sets = resolve_sets(event.get("sets"), before)
        flag_changes = event_sets.pop("flags", []) + result["flag_changes"]

        if event_sets:
            database.set_character(**event_sets)

        if flag_changes:
            database.set_character(flags=apply_flag_changes(
                database.get_character()["flags"], flag_changes
            ))

        now = database.get_character()

        if now["form"] != before["form"]:
            report["form_change"] = (before["form"], now["form"])
            database.set_character(form_day=before["day"])

            if now["form"] != "human":
                flag_changes.append(f"was_{now['form']}")
                database.set_character(flags=apply_flag_changes(
                    now["flags"], [f"was_{now['form']}"]
                ))

        report["flag_changes"] = flag_changes

        # Follow-ups: the event's own, then the option's.
        for followup in (event.get("followup"), result["followup"]):
            if followup:
                day = before["day"] + followup["in_days"]
                database.schedule_event(followup["event"], day)
                report["scheduled"].append((followup["event"], day))

        database.unschedule(event["id"], before["day"])

        database.save_history(
            before["day"], event["id"], event["title"],
            option["label"] + (" (fate)" if report["fate"] else ""),
            (votes or {}).get(option_index, 1),
            result["roll"], result["outcome"],
            voters=report["voters"], fate=report["fate"], age=before["age"]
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

    database.drop_expired(before["day"] - FOLLOWUP_GRACE_DAYS)

    # 2. Daily upkeep: wages, rent, recovery, stats settling.
    if report["after_event"]["alive"]:
        upkeep = daily_upkeep(report["after_event"])
        report["upkeep"] = upkeep

        database.update_character(merge(*(c for _, c in upkeep)))

        character = database.get_character()

        if character["health"] <= 0:
            if form_of(character).get("worn_out"):
                kill(form_of(character)["worn_out"])
            elif character["stress"] >= 80:
                kill("Worn out by stress")
            else:
                kill("Their health finally gave out")

        elif random.random() < old_age_death_chance(
                character["age"], character["form"]):
            kill("Died peacefully of old age")

    # 3. A new day (only for the living).
    sync_names()
    character = database.get_character()

    if character["alive"]:
        database.advance_day(days_per_year(character["age"]))
        after = database.get_character()
        report["birthday"] = after["age"] != before["age"]
    else:
        after = character
        report["died"] = True
        report["cause"] = character["cause_of_death"]

    report["after"] = after

    # 4. Achievements, and the hall of past lives when a life ends.
    report["achievements"] = check_achievements(after, report["died"])

    if report["died"]:
        report["life"] = record_life(after)
        report["epitaphs"] = epitaph_options(after, report["life"])

    return report


# -----------------------------------
# CARD CHECKS
# -----------------------------------

def card_problems(event):
    """Mistakes in a card's use of the engine's fields (empty if none)."""

    problems = []

    def check_effects(where, effects):
        for stat, value in (effects or {}).items():
            if stat not in STATS:
                problems.append(f"{where}: unknown stat '{stat}'")
            elif isinstance(value, str):
                sizes = MONEY_SIZES if stat == "money" else EFFECT_SIZES
                if value[:1] not in "+-" or value[1:] not in sizes:
                    problems.append(
                        f"{where}: '{value}' should be + or - and one of "
                        f"{', '.join(sizes)}"
                    )
            elif not isinstance(value, int):
                problems.append(f"{where}: {stat} must be a size or a number")

    def check_followup(where, followup):
        if followup is None:
            return
        if (not isinstance(followup, dict) or "event" not in followup
                or not isinstance(followup.get("in_days"), int)):
            problems.append(f"{where}: needs {{'event': id, 'in_days': n}}")
        elif not get_event(followup["event"]):
            problems.append(f"{where}: unknown event '{followup['event']}'")

    def check_flags(where, flags):
        if not isinstance(flags, list) or not all(
            isinstance(f, str) and f.lstrip("-") for f in flags
        ):
            problems.append(f"{where}: flags must be a list of names")

    def check_sets(where, sets):
        for field, value in (sets or {}).items():
            if field == "flags":
                check_flags(where, value)
            elif field == "living" and value not in LIVING:
                problems.append(f"{where}: living must be one of "
                                f"{', '.join(LIVING)}")
            elif field == "form" and value not in FORMS:
                problems.append(f"{where}: form must be one of "
                                f"{', '.join(FORMS)}")
            elif field == "partner" and value not in PARTNER:
                problems.append(f"{where}: partner must be one of "
                                f"{', '.join(PARTNER)}")
            elif field in ("income", "children", "pets"):
                if not (isinstance(value, int) or (
                        isinstance(value, str) and value[:1] in "+-"
                        and value[1:].isdigit())):
                    problems.append(f"{where}: {field} must be a number "
                                    "or a change like \"+1\"")
            elif field not in ("living", "partner", "form"):
                problems.append(f"{where}: can't set '{field}'")

    if "requires" in event:
        problems.append("'requires' was replaced by flags (see events/__init__.py)")

    texts = [("title", event.get("title", "")),
             ("description", event.get("description", ""))]
    texts += [(f"option '{option.get('label')}' {field}", option[field])
              for option in event["options"] for field in TEXT_FIELDS
              if isinstance(option.get(field), str)]

    for where, text in texts:
        for name in PLACEHOLDER.findall(text):
            if name not in flavour.NAME_FALLBACKS:
                problems.append(f"{where}: unknown name {{{name}}} (use "
                                + ", ".join("{" + n + "}"
                                            for n in flavour.NAME_FALLBACKS)
                                + ")")

    for form in event.get("forms", []):
        if form not in FORMS:
            problems.append(f"unknown form '{form}'")

    for stage in event.get("stages", []):
        if stage not in STAGE_IDS:
            problems.append(f"unknown stage '{stage}'")

    check_followup("followup", event.get("followup"))

    check_sets("sets", event.get("sets"))

    if "flags" in event.get("conditions", {}):
        check_flags("conditions", event["conditions"]["flags"])

    for option in event["options"]:
        where = f"option '{option.get('label')}'"
        check_effects(where, option.get("effects"))
        check_effects(where + " failure_effects", option.get("failure_effects"))
        check_followup(where + " followup", option.get("followup"))
        check_followup(where + " failure_followup",
                       option.get("failure_followup"))

        missing = [field for field in OUTCOME_TEXTS.values()
                   if not str(option.get(field, "")).strip()]
        if missing:
            problems.append(f"{where}: needs a text for "
                            f"{', '.join(missing)}")

        if option.get("difficulty", "normal") not in DIFFICULTY:
            problems.append(f"{where}: difficulty must be one of "
                            f"{', '.join(DIFFICULTY)}")

        for key in ("sets", "failure_sets"):
            check_sets(f"{where} {key}", option.get(key))

        if "flags" in option.get("conditions", {}):
            check_flags(where + " conditions", option["conditions"]["flags"])

    return problems


def _check_cards():
    problems = [
        f"{event['id']}: {problem}"
        for event in EVENTS for problem in card_problems(event)
    ]

    if problems:
        raise ValueError("Problems in event cards:\n" + "\n".join(problems))


_check_cards()
