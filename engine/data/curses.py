"""
Curses a voter can put on the character with /curse (engine/curses.py),
for a community token, once per voter per life. A curse is a trait
(data/traits.py) that lasts a few days: its checks change rolls and
its daily changes happen every day.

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

from ..types import Curse

CURSES: dict[str, Curse] = {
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

# A natural CURSE_BREAKS_ON on the day's roll breaks every curse on the
# character (the luck breaks it).
CURSE_BREAKS_ON = 20
