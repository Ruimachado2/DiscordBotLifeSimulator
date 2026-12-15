"""
Every number and table that tunes the game: stats, outcome levels,
rewards, daily costs, life stages, voting bonuses, tokens, scores...
Change the balance here; the rules that use them are in the other
engine modules.
"""

import re

import database

from ..types import Changes, MenuInfo, Option, Stage

STATS = ("happiness", "health", "fitness", "intelligence", "social", "money", "stress")


# Stats kept between 0 and 100. Money has no limit and can go negative.
BOUNDED_STATS = database.BOUNDED_STATS


# Largest bonus or penalty the character's state can add to a roll.
MAX_MODIFIER = 5

# Wild modifiers ignore that cap: they're added after it. A modifier is
# wild when its reason starts with this mark (wild omens use it).
WILD = "⚡"


# How many recent events are kept out of the draw to avoid repeats.
RECENT_EVENTS_BLOCKED = 5


# Fewer repeats (engine/event_draw.py). An event seen in the last
# REPEAT_WINDOW days is drawn less often: REPEAT_FLOOR times as often the
# day after, slowly back to normal by the end of the window. An event
# from a category seen in the last CATEGORY_RECENT_DAYS days is drawn
# CATEGORY_RECENT_FACTOR times as often, so the days vary more.
REPEAT_WINDOW = 40


REPEAT_FLOOR = 0.1


CATEGORY_RECENT_DAYS = 3


CATEGORY_RECENT_FACTOR = 0.5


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
LIVING: dict[str, tuple[str, int]] = {
    "parents": ("Living with parents", 0),
    "shared": ("Sharing a flat", 5),
    "own_place": ("Own place", 9),
}


# Relationships. Four character fields that cards change with "sets"
# and check in "conditions", like "living":
#   partner   "single", "dating" or "married"   {"partner": "dating"}
#   children  how many                           {"children": "+1"}
#   pets      how many                           {"pets": "-1"}
#   lovers    partners beside the main one        {"lovers": "+1"}
# Partner status -> (description, daily effects).
PARTNER: dict[str, tuple[str, Changes]] = {
    "single": ("Single", {}),
    "dating": ("Dating", {"happiness": 1, "money": -1}),
    "married": ("Married", {"happiness": 1}),
}


# More than one partner. "lovers" counts the partners beside the main
# one ({"lovers": "+1"} in sets, {"lovers": {"min": 1}} in conditions);
# a single character's lovers count too. Kept secret from a dating or
# married partner it's an affair, unless the "open_relationship" flag
# says the partner agreed (it's dropped when the main partner leaves).
#
# Every lover costs money and brings a little joy. An affair adds stress
# for each lover, up to AFFAIR_STRESS_MAX a day.
LOVER_PER_DAY = {"money": -1, "happiness": 1}


AFFAIR_STRESS_PER_DAY = 1


AFFAIR_STRESS_MAX = 3


# Juggling: every partner beyond the first makes romance harder. Options
# in JUGGLING_CATEGORIES get -JUGGLING_PENALTY per extra partner, and an
# option that would add a partner counts the one it adds too. The
# penalty ignores MAX_MODIFIER, so a big harem needs very lucky dice.
JUGGLING_PENALTY = 3


JUGGLING_CATEGORIES = ("affairs", "relationships", "dating_disasters")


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


# Debt weighs on the mind every day, more the deeper it goes: owing
# up to SMALL_DEBT is a nag, anything more is a real worry.
SMALL_DEBT = 20


SMALL_DEBT_TOLL = {"stress": 1, "happiness": -1}


DEBT_TOLL = {"stress": 3, "happiness": -2}


# Debt keeps you on edge, but on its own it won't push stress up to
# where it harms health: at DEBT_STRESS_CAP or more it only costs
# happiness. Something else has to tip a debtor over.
DEBT_STRESS_CAP = 75


# Parents chip in when a character living at home with no wages is in
# debt: up to this much a day, never past 0. A way out for broke teens
# that's slow enough that debt still matters.
PARENTS_HELP_PER_DAY = 3


# Owing more than this, items stop their direct debits: no running
# costs, and none of their daily joys either, until the debt is back
# under it. Their roll bonuses stay.
ITEMS_UNPAID_BELOW = -SMALL_DEBT


# Having a job is a little stressful every day.
WORK_STRESS_PER_DAY = 1


# Every day, these stats drift back towards normal: (normal, rate).
# The pull is gentler close to normal (see drift_change): a stat a little
# off normal barely moves, so the community's choices last, while one
# far off drifts at the full rate, so nothing sticks at the extremes.
DRIFT: dict[str, tuple[int, float]] = {
    "happiness": (50, 0.15),
    "social": (50, 0.12),
    "intelligence": (50, 0.06),
    "stress": (30, 0.10),
    "fitness": (50, 0.05),
}


# From this distance on, a stat drifts at its full rate; closer, slower.
DRIFT_DISTANCE = 25


# Intelligence at work: wages go up (or down) by this share for every
# point of intelligence away from 50, once it's at least
# SMART_WORK_THRESHOLD away. Intelligence 80 earns 30% more.
SMART_WORK_PER_POINT = 0.01


SMART_WORK_THRESHOLD = 15


# Social: good friends soften bad days, and loneliness wears you down.
FRIENDS_FROM = 70  # social at or above this...


FRIENDS_HELP_WHEN = {"happiness": 35, "stress": 60}  # ...on a bad day


FRIENDS_HELP = {"happiness": 2, "stress": -2}


LONELY_BELOW = 25


LONELY = {"happiness": -1}


HEALTH_RECOVERY_PER_DAY = 2


# Fitness (0-100, starts at 50 and slips back there without training).
# At FIT_FROM or more, rolls that check health get +FITNESS_ROLL_BONUS
# and health recovers FIT_RECOVERY faster; at UNFIT_BELOW or less,
# those rolls get -FITNESS_ROLL_BONUS.
FIT_FROM = 70


UNFIT_BELOW = 25


FITNESS_ROLL_BONUS = 1


FIT_RECOVERY = 1


# Fitness fades without training: on top of the drift, fitness above its
# normal loses 1 point every FITNESS_FADE_EVERY days.
FITNESS_FADE_EVERY = 3


# Injuries (engine/injuries.py): lasting "inj_" traits (listed in
# engine/data/traits.py). A failure that costs INJURY_HEALTH_LOSS health
# or more can leave one: INJURY_CHANCES gives the chance for a high and
# an extreme failure. Each injury lowers the most health the character
# can have by INJURY_MAX_HEALTH (never below MIN_MAX_HEALTH). A card
# heals one with "-inj_any" in its sets (the physio, events/activities/).
INJURY_HEALTH_LOSS = 5


INJURY_CHANCES = {0: 0.6, 1: 0.35, 2: 0.1}  # extreme, high and mild failure


INJURY_MAX_HEALTH = 5


MIN_MAX_HEALTH = 20


HEAL_INJURY = "inj_any"


INJURY_PREFIX = "inj_"


# Depression (engine/depression.py). Low days build up "gloom": a day
# ending with happiness at GLOOMY_HAPPINESS or less adds 1, and 1 more
# if stress is also GLOOMY_STRESS or more. Any other day takes 1 away.
# At DEPRESSION_AT gloom the character is depressed (the "depressed"
# flag). Gloom stops at GLOOM_MAX.
GLOOMY_HAPPINESS = 30


GLOOMY_STRESS = 60


DEPRESSION_AT = 8


GLOOM_MAX = 12


# While depressed, a good day (happiness at RECOVERY_HAPPINESS or more
# and stress under GLOOMY_STRESS) takes GOOD_DAY_RELIEF gloom away
# instead of 1; the depression lifts when gloom reaches 0. Cards can
# help with {"gloom": "-3"} in sets.
RECOVERY_HAPPINESS = 45


GOOD_DAY_RELIEF = 2


# What depression does: a penalty on every roll (but not on its own
# events: getting help is the way out), a lower everyday happiness
# (stats settle back to a sadder normal) and withdrawing from people
# every day. (No lost wages: debt is a common cause, and paying it off
# has to stay possible.)
DEPRESSED_ROLL_PENALTY = 2


DEPRESSED_HAPPINESS_NORMAL = -15


DEPRESSED_DAILY = {"social": -1}


OLD_AGE_FROM = 75


# Channel moments (engine/moments.py). High stakes: the first poll of
# every HIGH_STAKES_WEEKDAY (0 = Monday, 5 = Saturday) counts
# HIGH_STAKES_MULTIPLIER times: every stat change the option makes,
# good and bad, is multiplied.
HIGH_STAKES_WEEKDAY = 5


HIGH_STAKES_MULTIPLIER = 2


# Predictions (/predict): before a poll closes, players guess how the
# roll will go. A right "success" or "failure" counts as
# PREDICTION_INTERACTIONS interactions towards the player's next
# personal token; a right "natural 20" or "natural 1" gives
# PREDICTION_JACKPOT_TOKENS personal tokens (up to the usual maximum).
PREDICTIONS = {
    "success": "a success",
    "failure": "a failure",
    "natural_20": "a natural 20",
    "natural_1": "a natural 1",
}


PREDICTION_INTERACTIONS = 2


PREDICTION_JACKPOT_TOKENS = 1


# The last act of a life (engine/twilight.py). From FRAIL_FROM the
# character can have a health scare overnight (a fall, a bad chest...;
# the list is in engine/data/twilight.py): SCARE_CHANCE at FRAIL_FROM,
# SCARE_CHANCE_PER_YEAR more for every year after, up to
# SCARE_CHANCE_MAX. A fit character (fitness FIT_FROM or more) has
# them FIT_SCARE_FACTOR as often.
FRAIL_FROM = 68


SCARE_CHANCE = 0.03


SCARE_CHANCE_PER_YEAR = 0.01


SCARE_CHANCE_MAX = 0.15


FIT_SCARE_FACTOR = 0.5


# How frail or hale the character is changes the old-age death chance:
# at FRAIL_HEALTH health or less it's FRAIL_DEATH_FACTOR times as
# likely; fit (FIT_FROM) with HALE_HEALTH health or more, it's
# HALE_DEATH_FACTOR times.
FRAIL_HEALTH = 25


FRAIL_DEATH_FACTOR = 2.0


HALE_HEALTH = 50


HALE_DEATH_FACTOR = 0.5


# Bucket-list dreams ticked off in old age: "bucket_" flags from the
# cards in events/twilight/. BUCKET_LIST_GOAL of them earns Bucket List.
BUCKET_LIST_GOAL = 3


# Life stages, in order: (id, name, first age, days per year of age,
# money scale). Cards list the stages they happen in ("stages"), each
# stage ages at its own speed (a whole life is about 430 days), and
# money effects given as sizes are multiplied by the money scale.
STAGES = [
    Stage("teen", "Teen", 16, 14, 1.0),
    Stage("young_adult", "Young adult", 18, 10, 1.0),
    Stage("adult", "Adult", 25, 7, 1.5),
    Stage("senior", "Senior", 65, 5, 1.5),
]


STAGE_IDS = [stage.id for stage in STAGES]


# What effect sizes on cards are worth. "+M" happiness is +7, "-S" money
# is -10 (times the stage's money scale). A plain number on a card is
# used exactly as written, for the odd special case.
EFFECT_SIZES = {"XS": 3, "S": 5, "M": 7, "L": 10, "XL": 15, "XXL": 25}


MONEY_SIZES = {"XS": 5, "S": 10, "M": 15, "L": 25, "XL": 50, "XXL": 100}


# Option difficulty -> (name, roll bonus, reward multiplier). Hard options
# are less likely to work but pay out more; easy ones are the reverse.
DIFFICULTY: dict[str, tuple[str, int, float]] = {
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


# Most cards have 4 options, but any card can have 2 up to this many.
# The poll adds fate, veto and lucky buttons on top, and Discord fits 5
# buttons on a row, so this keeps a poll to two tidy rows.
MAX_OPTIONS = 7


# Some polls get an extra option: let fate pick one of the others at
# random, with a bonus to the roll.
FATE_CHANCE = 0.25


FATE_BONUS = 2


FATE_OPTION: Option = {
    "fate": True,
    "label": "Let fate decide",
    "description": f"A random option from above, with fate's blessing (+{FATE_BONUS} to the roll).",
    "success": "",
    "failure": "",
    "effects": {},
}


# The possessed voter (engine/possession.py): as a poll with at least
# POSSESS_MIN_VOTERS voters closes, this is the chance that one of them
# has their vote secretly turned to the opposite option. With two polls
# a day, about one possession a day.
POSSESSION_CHANCE = 0.5
POSSESS_MIN_VOTERS = 3


# Community tokens: one for every TOKEN_EVERY days of turnout streak, up
# to TOKENS_MAX. A token can veto an event, or reroll a failed roll.
TOKEN_EVERY = 5


TOKENS_MAX = 3


VETO_OPTION: Option = {
    "veto": True,
    "label": "Veto this event",
    "description": "Spend a community token to throw this event away. "
    "A new one is drawn straight away.",
    "success": "",
    "failure": "",
    "effects": {},
}


# The causes of death in daily life (cards have their own "deadly"
# texts). They are part of the death collection (engine/deaths.py), so
# changing one makes it a new way to die.
DEATH_STRESS = "Worn out by stress"
DEATH_HEALTH = "Their health finally gave out"
DEATH_OLD_AGE = "Died peacefully of old age"


# Freak mishaps (engine/mishaps.py): every night, MISHAP_CHANCE that a
# freak mishap ends the life, so careful play doesn't always reach old
# age. MISHAP_RUN_DOWN_FACTOR times as likely at MISHAP_RUN_DOWN_HEALTH
# health or less, or MISHAP_RUN_DOWN_STRESS stress or more;
# MISHAP_FIT_FACTOR times as likely when fit (fitness FIT_FROM+).
MISHAP_CHANCE = 0.0015


MISHAP_RUN_DOWN_FACTOR = 2.0


MISHAP_RUN_DOWN_HEALTH = 40


MISHAP_RUN_DOWN_STRESS = 75


MISHAP_FIT_FACTOR = 0.5


# Stress meltdowns (engine/meltdowns.py). From MELTDOWN_FROM stress the
# day's event may be a meltdown instead: MELTDOWN_BASE, plus
# MELTDOWN_PER_POINT for every point of stress above it, plus
# SPIRAL_BONUS for every meltdown in the last SPIRAL_DAYS days (the
# spiral), up to MELTDOWN_MAX.
MELTDOWN_FROM = 75
MELTDOWN_BASE = 0.08
MELTDOWN_PER_POINT = 0.012
SPIRAL_BONUS = 0.1
SPIRAL_DAYS = 7
MELTDOWN_MAX = 0.6


# Wants and fears (data/wishes.py). A want that doesn't come true in
# WANT_DAYS is let go; a fear that never comes up fades after FEAR_DAYS.
WANT_DAYS = 10
FEAR_DAYS = 10

# What a want or a fear does when it comes true, is let go or is beaten.
WANT_GRANTED: Changes = {"happiness": 10, "stress": -5}
WANT_MISSED: Changes = {"happiness": -3}
FEAR_CAME_TRUE: Changes = {"stress": 10, "happiness": -5}
FEAR_CONQUERED: Changes = {"happiness": 7, "stress": -7}

# Events that could make a want or a fear happen are this much likelier
# (2 = three times as likely), so they have a fair chance of coming up.
WISH_WEIGHT = 2


# Votes the players start themselves instead of waiting for an event:
# the shop (/shop, "shop" in the playtester) and activities (/activity,
# "do" in the playtester). Cards marked "shop": True or "activity": True
# hold their choices. A choice only happens if more than this share of
# the votes picked it; otherwise nothing happens.
MENU_MAJORITY = 0.5


# Each kind of menu: its name in the story, and its last choice, after
# the cards' own (picking it means nothing happens).
MENUS: dict[str, MenuInfo] = {
    "shop": {
        "title": "The shop",
        "leave": {
            "leave": True,
            "label": "Buy nothing",
            "description": "Walk out with your money still in your pocket.",
            "success": "",
            "failure": "",
            "effects": {},
        },
    },
    "activity": {
        "title": "Activities",
        "leave": {
            "leave": True,
            "label": "Do nothing",
            "description": "Stay in and put your feet up.",
            "success": "",
            "failure": "",
            "effects": {},
        },
    },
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


# The life score: points per day lived, per achievement, and per this
# much money left at the end.
SCORE_PER_DAY = 1


SCORE_PER_ACHIEVEMENT = 25


SCORE_MONEY_PER_POINT = 20


# What the next character inherits: an heirloom (a trait from data/traits.py),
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


# Away from home (engine/places.py, data/places.py). Abroad, the home job
# pays nothing and is given away after JOB_WAITS_DAYS days away. A
# character with a partner or children at home misses them every day.
JOB_WAITS_DAYS = 5


HOMESICK = {"stress": 2, "happiness": -1}


TEXT_FIELDS = (
    "label",
    "description",
    "success",
    "failure",
    "mild_success",
    "mild_failure",
    "critical_success",
    "critical_failure",
    "deadly",
)


PLACEHOLDER = re.compile(r"\{(\w+)\}")


# (stat, emoji and title, how it's described, needs at least)
VOTER_AWARDS = [
    ("backed_winner", "🎯 Most influential", "backed the winning option {n} times", 1),
    ("days", "🗳️ Most dedicated", "voted on {n} days", 1),
    ("deadly", "😈 Agent of chaos", "voted for {n} deadly options", 1),
    ("lucky", "🍀 Lucky charm", "was behind {n} natural 20s", 1),
    ("jinxed", "💀 Jinx", "was behind {n} natural 1s", 1),
    ("fate", "🎲 Fate's favourite", "let fate decide {n} times", 2),
    ("blessings", "😇 Guardian angel", "blessed the character {n} times", 1),
    ("curses", "🧿 Menace", "cursed the character {n} times", 1),
    ("backfired", "🔁 Hoist by their own petard", "had {n} curses come back at them", 1),
    ("kingmaker", "📣 Kingmaker", "shouted the winning option through {n} times", 1),
    ("patron", "💰 Patron", "sponsored {n} options that worked", 1),
    ("godparent", "🍼 Godparent", "named {n} of the people and pets in this life", 1),
    ("exorcist", "🕯️ Exorcist", "lifted {n} curses", 1),
    ("donated", "🎁 Philanthropist", "gave the community {n} tokens", 1),
    ("troublemaker", "😈 Troublemaker", "hexed other voters {n} times", 1),
    ("punching_bag", "🎯 Punching bag", "was hexed {n} times", 2),
]


# Momentum: after ROLL_AFTER high (or extreme) successes in a row the
# character is on a roll (+MOMENTUM_BONUS to every roll); after SLUMP_AFTER
# failures in a row, in a slump (-MOMENTUM_BONUS). A mild success doesn't
# count and ends either streak. It lasts until the streak breaks.
ROLL_AFTER = 4
SLUMP_AFTER = 2
MOMENTUM_BONUS = 1
