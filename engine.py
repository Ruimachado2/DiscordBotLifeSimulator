"""
The game rules, with no Discord code.

Both the Discord bot (game.py) and the offline tester (playtest.py) use
these functions, so testing offline exercises exactly the same logic the
players get. The whole day is played by play_day(); everything else is
the pieces it is made of.
"""

import random

import database
from events import EVENTS, get_event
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


def option_modifier(option, character):
    """
    Everything added to the D20 for this option: the character's state
    (capped at MAX_MODIFIER) plus the option's difficulty.
    """

    state = total_modifier(roll_modifiers(option, character))

    return state + difficulty_of(option)[1]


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

    reasons += unmet_conditions(event.get("conditions"), character)

    options = len(available_options(event, character))

    if options < 2:
        reasons.append(f"only {options} option(s) available")

    if event.get("once") and event["id"] in happened:
        reasons.append("already happened (once)")

    return reasons


def can_happen(event, character, happened):
    """Same rules as event_blockers, but stops at the first one that fails."""

    return (
        fits_age(event, character["age"])
        and not (event.get("once") and event["id"] in happened)
        and meets_conditions(event.get("conditions"), character)
        and len(available_options(event, character)) >= 2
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
        and not event.get("followup_only")
        and not event.get("once")
        and len(available_options(event, character)) >= 2
    ]

    return fallback, "fallback"


def choose_event(character=None):
    if character is None:
        character = database.get_character()

    eligible, _ = eligible_events(
        character, past_event_ids(), recent_event_titles(),
        database.get_scheduled()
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
        "narrative": (
            option["success"] if succeeded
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

    return 1 - (1 - per_year) ** (1 / days_per_year(age))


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
        "flag_changes": [],
        "scheduled": [],
    }

    # 1. The community's decision.
    if option_index is not None:
        option = available_options(event, before)[option_index]
        result = resolve_option(option, before, roll=roll)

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

        report["flag_changes"] = flag_changes

        # Follow-ups: the event's own, then the option's.
        for followup in (event.get("followup"), result["followup"]):
            if followup:
                day = before["day"] + followup["in_days"]
                database.schedule_event(followup["event"], day)
                report["scheduled"].append((followup["event"], day))

        database.unschedule(event["id"], before["day"])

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

    database.drop_expired(before["day"] - FOLLOWUP_GRACE_DAYS)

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
        database.advance_day(days_per_year(character["age"]))
        after = database.get_character()
        report["birthday"] = after["age"] != before["age"]
    else:
        after = character
        report["died"] = True
        report["cause"] = character["cause_of_death"]

    report["after"] = after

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

    if "requires" in event:
        problems.append("'requires' was replaced by flags (see events/__init__.py)")

    for stage in event.get("stages", []):
        if stage not in STAGE_IDS:
            problems.append(f"unknown stage '{stage}'")

    check_followup("followup", event.get("followup"))

    if "flags" in event.get("sets", {}):
        check_flags("sets", event["sets"]["flags"])

    if "flags" in event.get("conditions", {}):
        check_flags("conditions", event["conditions"]["flags"])

    for option in event["options"]:
        where = f"option '{option.get('label')}'"
        check_effects(where, option.get("effects"))
        check_effects(where + " failure_effects", option.get("failure_effects"))
        check_followup(where + " followup", option.get("followup"))
        check_followup(where + " failure_followup",
                       option.get("failure_followup"))

        if option.get("difficulty", "normal") not in DIFFICULTY:
            problems.append(f"{where}: difficulty must be one of "
                            f"{', '.join(DIFFICULTY)}")

        for key in ("sets", "failure_sets"):
            if "flags" in option.get(key, {}):
                check_flags(f"{where} {key}", option[key]["flags"])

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
