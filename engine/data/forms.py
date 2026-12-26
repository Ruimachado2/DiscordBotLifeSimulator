"""
Forms: what the character currently is. Everyone starts human; events
can turn them into something else with "sets": {"form": "vampire"} (and
back with {"form": "human"}). Events and options check the form in
conditions: {"form": "werewolf"}, {"form": ["vampire", "zombie"]}.

Each form can have:
    name, emoji, description   shown to players
    daily        stat changes every day, e.g. {"stress": 1}
    checks       roll bonus when an option checks these stats
    ageless      True: never dies of old age, health doesn't fade with age
    no_healing   True: health doesn't recover by itself
    healing      health recovered per day, if not the usual
    no_money     True: no wages, rent or spending (e.g. living in a pond)
    own_events_only  True: only events that list this form in "forms"
                 can happen (the frog's life is very limited)
    worn_out     cause of death when health runs out in daily life
    no_mutations True: can't get new mutations (old ones stay), and
                 mutation cards aren't drawn
"""

from ..types import Form

FORMS: dict[str, Form] = {
    "human": {
        "name": "Human",
        "emoji": "🧑",
        "description": "Perfectly ordinary",
    },
    "werewolf": {
        "name": "Werewolf",
        "emoji": "🐺",
        "description": "Strong and hairy; nobody votes on full moon nights",
        "daily": {"stress": 1},
        "checks": {"health": 2},
    },
    "vampire": {
        "name": "Vampire",
        "emoji": "🧛",
        "description": "Never ages, very charming, always being hunted",
        "daily": {"happiness": -1},
        "checks": {"social": 2},
        "ageless": True,
        "healing": 1,
    },
    "frog": {
        "name": "Frog",
        "emoji": "🐸",
        "description": "Small, green, lives in a pond, needs a kiss. Too small to mutate",
        "daily": {"social": -1, "stress": -1},
        "no_money": True,
        "own_events_only": True,
        "no_mutations": True,
    },
    "zombie": {
        "name": "Zombie",
        "emoji": "🧟",
        "description": "Never stressed, never heals, slowly falling apart. Dead flesh doesn't mutate",
        "daily": {"health": -1, "intelligence": -1, "stress": -3},
        "checks": {"health": 1},
        "no_healing": True,
        "worn_out": "Fell apart completely, one bit at a time",
        "no_mutations": True,
    },
    # The crazy scientist's shrink ray (events/cast/scientist_shrink_ray.py).
    # Its cards are events/miniature/, plus Thimbledown's (data/places.py).
    "miniature": {
        "name": "Miniature",
        "emoji": "🐜",
        "description": "No taller than a thimble. Everything is huge and nobody can hear you",
        "daily": {"stress": 1},
        "checks": {"social": -2},
        "no_money": True,
        "own_events_only": True,
        "worn_out": "Too small to carry on, and too small to be found",
    },
}
