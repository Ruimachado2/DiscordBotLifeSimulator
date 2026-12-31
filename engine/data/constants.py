"""
Every number and table that tunes the game: stats, outcome levels,
rewards, daily costs, life stages, voting bonuses, tokens, scores...
Change the balance here; the rules that use them are in the other
engine modules.
"""

import re

import database

from ..types import Changes, MenuInfo, Option, Stage

STATS = (
    "happiness",
    "health",
    "fitness",
    "intelligence",
    "academics",
    "job_performance",
    "social",
    "money",
    "stress",
)


# Stats kept between 0 and 100. Money has no limit and can go negative.
BOUNDED_STATS = database.BOUNDED_STATS


# Largest bonus or penalty the character's state can add to a roll.
MAX_MODIFIER = 5

# Wild modifiers ignore that cap: they're added after it. A modifier is
# wild when its reason starts with this mark (wild omens use it).
WILD_MARK = "⚡"


# How many recent events are kept out of the draw to avoid repeats.
RECENT_EVENTS_BLOCKED = 5


# Fewer repeats (engine/event_draw.py). An event seen in the last
# REPEAT_WINDOW_DAYS is drawn less often: REPEAT_MIN_FACTOR times as often the
# day after, slowly back to normal by the end of the window. An event
# from a category seen in the last CATEGORY_RECENT_DAYS days is drawn
# CATEGORY_RECENT_FACTOR times as often, so the days vary more.
REPEAT_WINDOW_DAYS = 40


REPEAT_MIN_FACTOR = 0.1


CATEGORY_RECENT_DAYS = 3


CATEGORY_RECENT_FACTOR = 0.5


# Outcome levels.
CRITICAL_FAILURE, HIGH_FAILURE, MILD_FAILURE = 0, 1, 2


MILD_SUCCESS, HIGH_SUCCESS, CRITICAL_SUCCESS = 3, 4, 5


# The lowest total (roll plus modifier) that reaches each level. Anything
# lower than a mild failure is a high failure. Only a natural 1 or 20 is
# extreme.
TOTAL_TO_GET_MILD_FAILURE = 7


TOTAL_TO_GET_MILD_SUCCESS = 11


TOTAL_TO_GET_HIGH_SUCCESS = 15


# The University Decision (this event) is booked for the day the character
# reaches this age, so every life gets to choose.
AGE_TO_DECIDE_UNIVERSITY = 18
# How long a course lasts: graduation is booked this far ahead (university.py).
UNIVERSITY_DAYS = 30
GRADUATION_CARD = "college_graduation_goose"


UNIVERSITY_EVENT_ID = "university"

# The birthday that brings the four doors (events/paths/), and the card.
AGE_TO_CHOOSE_PATH = 22
PATH_EVENT_ID = "path_fork"


# How much of an option's rewards (its positive effects) you get.
REWARD_MULTIPLIERS = {5: 1.5, 4: 1, 3: 0.5}


# On a failure without "failure_effects", the rewards are lost and
# turned into a smaller penalty.
DEFAULT_FAILURE_MULTIPLIERS = {2: -0.5, 1: -0.75, 0: -1}


# How hard an option's "failure_effects" hit.
FAILURE_EFFECT_MULTIPLIERS = {2: 0.5, 1: 1, 0: 1.5}


# Where the character lives -> (description, rent and bills per day).
HOUSING: dict[str, tuple[str, int]] = {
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
PARTNER_STATUSES: dict[str, tuple[str, Changes]] = {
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
# for each lover, up to AFFAIR_STRESS_PER_DAY_MAX a day.
LOVER_PER_DAY = {"money": -1, "happiness": 1}


AFFAIR_STRESS_PER_DAY = 1


AFFAIR_STRESS_PER_DAY_MAX = 3


# Juggling: every partner beyond the first makes romance harder. Options
# in JUGGLING_CATEGORIES get -JUGGLING_PENALTY_PER_LOVER per extra partner, and an
# option that would add a partner counts the one it adds too. The
# penalty ignores MAX_MODIFIER, so a big harem needs very lucky dice.
JUGGLING_PENALTY_PER_LOVER = 3


JUGGLING_CATEGORIES = ("affairs", "relationships", "dating_disasters")


# Cupid's Charm (a rare item): whoever owns it (CUPIDS_CHARM_FLAG, a trait)
# rolls a natural 20 on every option in these categories, so love always works.
CUPIDS_CHARM_FLAG = "item_cupids_charm"


CUPIDS_CHARM_CATEGORIES = JUGGLING_CATEGORIES


# The Sad Moon's Second Thought (a rare item): when its owner
# (SECOND_THOUGHT_FLAG, a trait) rolls a natural 1, the die is rolled once
# more and the better roll counts. After SECOND_THOUGHT_USES rerolls it
# fades away. Each use but the last is remembered as a flag.
SECOND_THOUGHT_FLAG = "item_sad_moons_second_thought"


SECOND_THOUGHT_USES = 3


SECOND_THOUGHT_USED_FLAGS = tuple(
    f"second_thought_used_{use}" for use in range(1, SECOND_THOUGHT_USES)
)


# The Flask of Hindsight (a rare item): whoever owns it (FLASK_FLAG, a trait)
# can't die of a freak mishap and never picks up a new injury.
FLASK_FLAG = "item_flask_of_hindsight"


# The Never-Quite-Dark Star (a rare item): for its owner (STAR_FLAG, a trait) happiness
# never ends a day below STAR_HAPPINESS_MIN, and gloom builds half as fast.
# The minimum is under HAPPINESS_TO_ADD_GLOOM on purpose: depression is much
# harder to get, not impossible.
STAR_FLAG = "item_never_quite_dark_star"


STAR_HAPPINESS_MIN = 20


# Children cost money and stress (per child, stress at most
# CHILD_STRESS_PER_DAY_MAX a day) and bring joy, until the character reaches
# AGE_WHEN_CHILDREN_LEAVE_HOME; after that the grown-up kids just visit.
CHILD_MONEY_PER_DAY = -1


CHILD_STRESS_PER_DAY = 1


CHILD_STRESS_PER_DAY_MAX = 2


CHILDREN_JOY_PER_DAY = {"happiness": 1}


AGE_WHEN_CHILDREN_LEAVE_HOME = 55


GROWN_UP_CHILDREN_JOY_PER_DAY = {"happiness": 1}


# Pets cost a little each and make every day nicer.
PET_MONEY_PER_DAY = -1


PETS_JOY_PER_DAY = {"stress": -1}


# Money above this is slowly spent on treats and lifestyle (a share of it
# every day), so savings level off instead of growing forever.
MONEY_TO_START_LIFESTYLE_SPENDING = 100


LIFESTYLE_SPENDING_SHARE_PER_DAY = 0.02


# Debt weighs on the mind every day, more the deeper it goes: owing
# up to SMALL_DEBT_LIMIT is a nag, anything more is a real worry.
SMALL_DEBT_LIMIT = 20


SMALL_DEBT_TOLL_PER_DAY = {"stress": 1, "happiness": -1}


DEEP_DEBT_TOLL_PER_DAY = {"stress": 3, "happiness": -2}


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
MONEY_TO_STOP_PAYING_ITEMS = 0


# Having a job is a little stressful every day.
WORK_STRESS_PER_DAY = 1


# Every day, these stats drift back towards normal: (normal, rate).
# The pull is gentler close to normal (see drift_change): a stat a little
# off normal barely moves, so the community's choices last, while one
# far off drifts at the full rate, so nothing sticks at the extremes.
STAT_DRIFT: dict[str, tuple[int, float]] = {
    "happiness": (50, 0.15),
    "social": (50, 0.12),
    "intelligence": (50, 0.06),
    "academics": (50, 0.04),
    "job_performance": (50, 0.04),
    "stress": (30, 0.10),
    "fitness": (50, 0.05),
}


# Stats that only apply some of the time (engine/conditional_stats.py):
# academics at school or college, job performance with a job. While off
# they are hidden and, unless in STATS_KEPT_WHEN_OFF, sit at
# STAT_ON_ARRIVAL_VALUE, ready for the next one.
# The character has a job while they carry this flag. Money coming in isn't
# enough: a side business pays without being a job.
JOB_FLAG = "has_job"

CONDITIONAL_STATS = ("academics", "job_performance")


STAT_ON_ARRIVAL_VALUE = 50


# Conditional stats that keep their value while off, because they are
# worth something afterwards: grades become qualifications.
STATS_KEPT_WHEN_OFF = ("academics",)


# From this distance on, a stat drifts at its full rate; closer, slower.
DISTANCE_TO_DRIFT_AT_FULL_RATE = 25


# Stats at work: wages go up (or down) by this share for every point of
# the stat away from 50, once it's at least STAT_GAP_TO_CHANGE_WAGES
# away. Intelligence 80 earns 30% more. Academics counts as
# qualifications (it keeps its value after school), job performance as
# how well the job is going.
WAGE_SHARE_PER_POINT: dict[str, float] = {
    "intelligence": 0.01,
    "academics": 0.005,
    "job_performance": 0.008,
}


STAT_GAP_TO_CHANGE_WAGES = 15


# A new job's pay (a card that sets the income) is better or worse by
# this share for every academics point away from 50, with the same gap.
# Academics 80 gets offers 24% higher.
OFFER_SHARE_PER_ACADEMICS_POINT = 0.008


# Social: good friends soften bad days, and loneliness wears you down.
SOCIAL_TO_HAVE_FRIENDS = 70  # social at or above this...


BAD_DAY_FOR_FRIENDS_TO_HELP = {"happiness": 35, "stress": 60}  # ...on a bad day


FRIENDS_HELP_ON_BAD_DAY = {"happiness": 2, "stress": -2}


SOCIAL_TO_BE_LONELY = 25


LONELY_PER_DAY = {"happiness": -1}


HEALTH_RECOVERY_PER_DAY = 2


# Fitness (0-100, starts at 50 and slips back there without training).
# At FITNESS_TO_BE_FIT or more, rolls that check health get +FITNESS_ROLL_BONUS
# and health recovers FIT_EXTRA_HEALTH_RECOVERY faster; at FITNESS_TO_BE_UNFIT or less,
# those rolls get -FITNESS_ROLL_BONUS.
FITNESS_TO_BE_FIT = 70


FITNESS_TO_BE_UNFIT = 25


FITNESS_ROLL_BONUS = 1


FIT_EXTRA_HEALTH_RECOVERY = 1


# Fitness fades without training: on top of the drift, fitness above its
# normal loses 1 point every DAYS_TO_LOSE_FITNESS_POINT days.
DAYS_TO_LOSE_FITNESS_POINT = 3


# Injuries (engine/injuries.py): lasting "inj_" traits (listed in
# engine/data/traits.py). A failure that costs HEALTH_LOSS_TO_RISK_INJURY health
# or more can leave one: INJURY_CHANCES gives the chance for a high and
# an extreme failure. Each injury lowers the most health the character
# can have by MAX_HEALTH_LOST_PER_INJURY (never below LOWEST_MAX_HEALTH). A card
# heals one with "-inj_any" in its sets (the physio, events/activities/).
HEALTH_LOSS_TO_RISK_INJURY = 5


INJURY_CHANCES = {0: 0.6, 1: 0.35, 2: 0.1}  # extreme, high and mild failure


MAX_HEALTH_LOST_PER_INJURY = 5


LOWEST_MAX_HEALTH = 20


HEAL_ANY_INJURY_FLAG = "inj_any"


INJURY_PREFIX = "inj_"


# Depression (engine/depression.py). Low days build up "gloom": a day
# ending with happiness at HAPPINESS_TO_ADD_GLOOM or less adds 1, and 1 more
# if stress is also STRESS_TO_ADD_MORE_GLOOM or more. Any other day takes 1 away.
# At GLOOM_TO_BE_DEPRESSED gloom the character is depressed (the "depressed"
# flag). Gloom stops at GLOOM_MAX.
HAPPINESS_TO_ADD_GLOOM = 30


STRESS_TO_ADD_MORE_GLOOM = 60


GLOOM_TO_BE_DEPRESSED = 8


GLOOM_MAX = 12


# While depressed, a good day (happiness at HAPPINESS_FOR_GOOD_DAY or more
# and stress under STRESS_TO_ADD_MORE_GLOOM) takes GLOOM_LIFTED_ON_GOOD_DAY gloom away
# instead of 1; the depression lifts when gloom reaches 0. Cards can
# help with {"gloom": "-3"} in sets.
HAPPINESS_FOR_GOOD_DAY = 45


GLOOM_LIFTED_ON_GOOD_DAY = 2


# What depression does: a penalty on every roll (but not on its own
# events: getting help is the way out), a lower everyday happiness
# (stats settle back to a sadder normal) and withdrawing from people
# every day. (No lost wages: debt is a common cause, and paying it off
# has to stay possible.)
DEPRESSED_ROLL_PENALTY = 2


DEPRESSED_HAPPINESS_NORMAL_SHIFT = -15


DEPRESSED_PER_DAY = {"social": -1}


AGE_TO_RISK_OLD_AGE_DEATH = 75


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


# The last act of a life (engine/twilight.py). From AGE_TO_BE_FRAIL the
# character can have a health scare overnight (a fall, a bad chest...;
# the list is in engine/data/twilight.py): SCARE_BASE_CHANCE at AGE_TO_BE_FRAIL,
# SCARE_CHANCE_PER_YEAR more for every year after, up to
# SCARE_CHANCE_MAX. A fit character (fitness FITNESS_TO_BE_FIT or more) has
# them FIT_SCARE_FACTOR as often.
AGE_TO_BE_FRAIL = 68


SCARE_BASE_CHANCE = 0.03


SCARE_CHANCE_PER_YEAR = 0.01


SCARE_CHANCE_MAX = 0.15


FIT_SCARE_FACTOR = 0.5


# How frail or hale the character is changes the old-age death chance:
# at HEALTH_TO_BE_FRAIL health or less it's FRAIL_DEATH_FACTOR times as
# likely; fit (FITNESS_TO_BE_FIT) with HEALTH_TO_BE_HALE health or more, it's
# HALE_DEATH_FACTOR times.
HEALTH_TO_BE_FRAIL = 25


FRAIL_DEATH_FACTOR = 2.0


HEALTH_TO_BE_HALE = 50


HALE_DEATH_FACTOR = 0.5


# Bucket-list dreams ticked off in old age: "bucket_" flags from the
# cards in events/twilight/. BUCKET_DREAMS_TO_GET_ACHIEVEMENT of them earns Bucket List.
BUCKET_DREAMS_TO_GET_ACHIEVEMENT = 3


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
# RUNNER_UP_SHARE_TO_BE_TORN of the winner's votes, or a tie) gets a penalty.
VOTERS_TO_GET_UNANIMOUS_BONUS = 3


UNANIMOUS_BONUS = 1


RUNNER_UP_SHARE_TO_BE_TORN = 0.8


TORN_PENALTY = -1


# Turnout streak: days in a row with at least VOTERS_TO_KEEP_STREAK voters.
# From STREAK_DAYS_TO_GET_BONUS in a row, every roll gets STREAK_BONUS.
VOTERS_TO_KEEP_STREAK = 3


STREAK_DAYS_TO_GET_BONUS = 3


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
# VOTERS_TO_ALLOW_POSSESSION voters closes, this is the chance that one of them
# has their vote secretly turned to the opposite option. With two polls
# a day, about one possession a day.
POSSESSION_CHANCE = 0.5
VOTERS_TO_ALLOW_POSSESSION = 3


# Community tokens: one for every STREAK_DAYS_TO_GET_TOKEN days of turnout streak, up
# to COMMUNITY_TOKENS_MAX. A token can veto an event, or reroll a failed roll.
STREAK_DAYS_TO_GET_TOKEN = 5


COMMUNITY_TOKENS_MAX = 3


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
DEATH_WILTED = "Wilted in Lintwold for want of a bit of sun"


# Freak mishaps (engine/mishaps.py): every night, CLOSE_SHAVE_CHANCE of a
# near miss, which is a warning. Until it's put right, every night has
# MISHAP_CHANCE that the same thing comes back and ends the life. So
# careful play doesn't always reach old age, but nobody dies unwarned.
# Both are MISHAP_RUN_DOWN_FACTOR times as likely at HEALTH_TO_BE_RUN_DOWN
# health or less, or STRESS_TO_BE_RUN_DOWN stress or more;
# MISHAP_FIT_FACTOR times as likely when fit (fitness FITNESS_TO_BE_FIT+).
CLOSE_SHAVE_CHANCE = 0.004
MISHAP_CHANCE = 0.04


MISHAP_RUN_DOWN_FACTOR = 2.0


HEALTH_TO_BE_RUN_DOWN = 40


STRESS_TO_BE_RUN_DOWN = 75


MISHAP_FIT_FACTOR = 0.5


# Stress meltdowns (engine/meltdowns.py). From STRESS_TO_RISK_MELTDOWN stress the
# day's event may be a meltdown instead: MELTDOWN_BASE_CHANCE, plus
# MELTDOWN_CHANCE_PER_STRESS for every point of stress above it, plus
# SPIRAL_CHANCE_PER_MELTDOWN for every meltdown in the last SPIRAL_WINDOW_DAYS (the
# spiral), up to MELTDOWN_MAX_CHANCE.
STRESS_TO_RISK_MELTDOWN = 80
MELTDOWN_BASE_CHANCE = 0.08
MELTDOWN_CHANCE_PER_STRESS = 0.01
SPIRAL_CHANCE_PER_MELTDOWN = 0.05
SPIRAL_WINDOW_DAYS = 7
MELTDOWN_MAX_CHANCE = 0.6


# Wants and fears (data/wishes.py). A want that doesn't come true in
# DAYS_TO_LET_WANT_GO is let go; a fear that never comes up fades after DAYS_TO_FORGET_FEAR.
DAYS_TO_LET_WANT_GO = 10
DAYS_TO_FORGET_FEAR = 10

# What a want or a fear does when it comes true, is let go or is beaten.
WANT_GRANTED: Changes = {"happiness": 10, "stress": -5}
WANT_MISSED: Changes = {"happiness": -3}
FEAR_CAME_TRUE: Changes = {"stress": 10, "happiness": -5}
FEAR_CONQUERED: Changes = {"happiness": 7, "stress": -7}

# Events that could make a want or a fear happen are this much likelier
# (2 = three times as likely), so they have a fair chance of coming up.
WISH_EXTRA_WEIGHT = 2


# Votes the players start themselves instead of waiting for an event:
# the shop (/shop, "shop" in the playtester) and activities (/activity,
# "do" in the playtester). Cards marked "shop": True or "activity": True
# hold their choices. A choice only happens if more than this share of
# the votes picked it; otherwise nothing happens.
VOTE_SHARE_TO_PICK_MENU_CHOICE = 0.5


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
    "home": {
        "title": "Homes",
        "leave": {
            "leave": True,
            "label": "Stay put",
            "description": "Home is where your things already are.",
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
    HIGH_FAILURE: "High failure",
    MILD_FAILURE: "Mild failure",
    MILD_SUCCESS: "Mild success",
    HIGH_SUCCESS: "High success",
    CRITICAL_SUCCESS: "Extreme success",
}


OUTCOME_TEXTS = {
    CRITICAL_FAILURE: "critical_failure",
    HIGH_FAILURE: "failure",
    MILD_FAILURE: "mild_failure",
    MILD_SUCCESS: "mild_success",
    HIGH_SUCCESS: "success",
    CRITICAL_SUCCESS: "critical_success",
}


# The life score: points per day lived, per achievement, and per this
# much money left at the end.
SCORE_PER_DAY = 1


SCORE_PER_ACHIEVEMENT = 25


MONEY_TO_GET_SCORE_POINT = 20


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
# pays nothing and is given away after DAYS_AWAY_TO_LOSE_JOB. A
# character with a partner or children at home misses them every day.
DAYS_AWAY_TO_LOSE_JOB = 5


HOMESICK_PER_DAY = {"stress": 2, "happiness": -1}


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


PLACEHOLDER_PATTERN = re.compile(r"\{(\w+)\}")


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


# Momentum: after SUCCESSES_TO_BE_ON_A_ROLL high (or extreme) successes in a row the
# character is on a roll (+MOMENTUM_BONUS to every roll); after FAILURES_TO_BE_IN_A_SLUMP
# failures in a row, in a slump (-MOMENTUM_BONUS). A mild success doesn't
# count and ends either streak. It lasts until the streak breaks.
SUCCESSES_TO_BE_ON_A_ROLL = 4
FAILURES_TO_BE_IN_A_SLUMP = 2
MOMENTUM_BONUS = 1


# How many of the things that sway a roll the poll names under an option.
REASONS_SHOWN = 2


# Picking an option the character has picked before in this life: they
# learnt more from getting it wrong than from getting it right.
LEARNT_FROM_FAILURE_BONUS = 2
DONE_BEFORE_BONUS = 1
