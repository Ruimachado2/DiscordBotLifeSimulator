"""
Personal tokens (engine/tokens.py): each player's own tokens and how
the character feels about them (favour), for the current life only.

Players earn a token for every INTERACTIONS_TO_GET_TOKEN things they do in
the game (a poll vote, a vote in the shop or an activity, opening one),
holding at most PERSONAL_TOKENS_MAX. They spend them with /token: one
action a day each, always announced with their name.

Favour goes from FAVOUR_MIN to FAVOUR_MAX. Kind actions raise it and
mean ones lower it. A disliked player's vote counts for less and they
are likelier to be the possessed voter; a favoured player wins ties.

Spells (blessings and curses) are traits (data/traits.py) that last a
few days:

    "curse_name": {
        "name": "Shown to players",
        "emoji": "🧿",
        "description": "What it does, in a few words",
        "days": 3,                    # how long it lasts
        "checks": {"social": -2},     # like traits
        "daily": {"happiness": -2},   # (optional) every day
        "categories": {...},          # (optional) likelier events
    }
"""

from ..types import Spell

INTERACTIONS_TO_GET_TOKEN = 10
PERSONAL_TOKENS_MAX = 3

FAVOUR_MIN = -5
FAVOUR_MAX = 5

# At FAVOUR_TO_BE_DISLIKED favour or less a player's vote counts DISLIKED_VOTE_WEIGHT, and
# they are DISLIKED_POSSESSION_FACTOR times as likely to be possessed. At
# FAVOUR_TO_BE_FAVOURED or more they win ties.
FAVOUR_TO_BE_DISLIKED = -3
DISLIKED_VOTE_WEIGHT = 0.5
DISLIKED_POSSESSION_FACTOR = 3
FAVOUR_TO_BE_FAVOURED = 3

# Loud voice: the player's vote counts LOUD_VOTE_WEIGHT times in today's poll.
# If what they shouted for wins and then fails, the character blames
# them (LOUD_BLAMED_FAVOUR).
LOUD_VOTE_WEIGHT = 2
LOUD_BLAMED_FAVOUR = -1

# Sponsor an option: SPONSOR_BONUS to its roll if it wins, at most
# SPONSOR_BONUS_MAX from every sponsor together. If it then succeeds the
# sponsor gains SPONSOR_FAVOUR, and if it fails they lose it.
SPONSOR_BONUS = 1
SPONSOR_BONUS_MAX = 2
SPONSOR_FAVOUR = 1

# Name it: a player picks the name of the next partner, baby or pet
# (NAMEABLE: {names key: what players call it}). When the name is used
# the character loves it: NAMED_FAVOUR. Names are NAME_MAX_LENGTH at most.
NAMEABLE = {"partner": "partner", "children": "baby", "pets": "pet"}
NAMED_FAVOUR = 1
NAME_MAX_LENGTH = 24

# Exorcise: the player can't be possessed today, and the newest curse on
# the character is lifted (EXORCISE_FAVOUR if there was one).
EXORCISE_FAVOUR = 1

# Donate: PERSONAL_TOKENS_TO_GET_COMMUNITY_TOKEN personal tokens become one community token (if the
# community has fewer than COMMUNITY_TOKENS_MAX). Generous: DONATE_FAVOUR.
PERSONAL_TOKENS_TO_GET_COMMUNITY_TOKEN = 3
DONATE_FAVOUR = 2

# Hexes: tokens spent on another player instead of the character
# (engine/hexes.py). Each player can be hexed once a day. Whoever is
# hexed gets a free revenge hex on whoever did it, for REVENGE_DAYS.
# Steal works on a D20 of ROLL_TO_STEAL or more; otherwise the thief is
# caught and the token goes to their target.
HEXES = {
    "possess": ("👻", "Possess", "their vote is turned round in today's poll"),
    "mute": ("🤐", "Mute", "their vote doesn't count in today's poll"),
    "swap": ("🔀", "Swap", "your vote and theirs swap places in today's poll"),
    "steal": ("🦝", "Steal", "try to take one of their tokens"),
}
REVENGE_DAYS = 2
ROLL_TO_STEAL = 11

# How spells change the caster's favour.
BLESS_FAVOUR = 1
CURSE_FAVOUR = -2

# A natural ROLL_TO_BREAK_CURSES on the day's roll breaks every curse and
# sends it back: each caster loses all their tokens and BACKFIRE_FAVOUR.
ROLL_TO_BREAK_CURSES = 20
BACKFIRE_FAVOUR = -1

# What each favour is called, from the lowest up: the first entry whose
# number is at or above the favour.
FAVOUR_WORDS = [
    (-4, "Can't stand you"),
    (-3, "Wary of you"),
    (-1, "Not keen"),
    (0, "Neutral"),
    (2, "Likes you"),
    (4, "Trusts you"),
    (FAVOUR_MAX, "Adores you"),
]

CURSES: dict[str, Spell] = {
    "curse_hiccups": {
        "name": "Curse of the Eternal Hiccups",
        "emoji": "🫧",
        "description": "Hiccups. Constantly. Including in job interviews",
        "days": 3,
        "checks": {"social": -2, "intelligence": -1},
    },
    "curse_butterfingers": {
        "name": "Curse of Butterfingers",
        "emoji": "🧈",
        "description": "Drops everything, including the ball",
        "days": 3,
        "checks": {"health": -2, "fitness": -1},
        "categories": {"food_disasters": 1},
    },
    "curse_raincloud": {
        "name": "Curse of the Personal Raincloud",
        "emoji": "🌧️",
        "description": "A small cloud follows them everywhere. It rains on them only",
        "days": 3,
        "checks": {"happiness": -1},
        "daily": {"happiness": -2, "stress": 1},
    },
    "curse_bad_luck": {
        "name": "Curse of the Black Cat",
        "emoji": "🐈‍⬛",
        "description": "Ladders, mirrors, cats. The works",
        "days": 2,
        "checks": {"happiness": -1, "health": -1, "social": -1, "intelligence": -1},
    },
    "curse_chatterbox": {
        "name": "Curse of Oversharing",
        "emoji": "🗯️",
        "description": "Says every thought out loud. Every single one",
        "days": 3,
        "checks": {"social": -2},
        "daily": {"stress": 2},
        "categories": {"dating_disasters": 1, "friends": 0.5},
    },
    "curse_broke": {
        "name": "Curse of the Leaky Wallet",
        "emoji": "💸",
        "description": "Money just... falls out. Nobody knows where it goes",
        "days": 3,
        "daily": {"money": -3},
        "categories": {"money_madness": 1},
    },
}

BLESSINGS: dict[str, Spell] = {
    "bless_lucky_socks": {
        "name": "Lucky Socks",
        "emoji": "🧦",
        "description": "Odd socks, perfect luck",
        "days": 3,
        "checks": {"happiness": 1, "health": 1, "social": 1, "intelligence": 1},
    },
    "bless_glowing_skin": {
        "name": "Glowing Skin",
        "emoji": "✨",
        "description": "Radiant. People keep asking about the moisturiser",
        "days": 3,
        "checks": {"social": 2},
        "daily": {"happiness": 1},
    },
    "bless_main_character": {
        "name": "Main Character Energy",
        "emoji": "🎬",
        "description": "The soundtrack swells whenever they walk in",
        "days": 2,
        "checks": {"social": 1, "happiness": 2},
    },
    "bless_big_brain": {
        "name": "Big Brain Week",
        "emoji": "🧠",
        "description": "Everything clicks. Even the crossword",
        "days": 3,
        "checks": {"intelligence": 2},
    },
    "bless_iron_stomach": {
        "name": "Iron Stomach",
        "emoji": "🥘",
        "description": "Can eat anything. Has been tested",
        "days": 3,
        "checks": {"health": 2},
        "categories": {"food_disasters": 0.5},
    },
    "bless_zen": {
        "name": "Inner Zen",
        "emoji": "🧘",
        "description": "Nothing gets to them. Nothing at all",
        "days": 3,
        "daily": {"stress": -2},
    },
}

SPELLS: dict[str, Spell] = {**CURSES, **BLESSINGS}
