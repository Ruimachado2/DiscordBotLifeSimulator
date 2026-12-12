"""
Traits: flags that give the character a lasting bonus.

Events and options give flags with "sets": {"flags": ["spider_powers"]}.
Most flags are just story memory (used by other events' conditions), but a
flag listed here is also a trait: it is shown in the character's status,
and when an option checks one of the stats in "checks", the bonus is added
to the roll.

    "flag_name": {
        "name": "Shown to players",
        "description": "What it does, in a few words",
        "checks": {"health": 2},   # +2 on rolls that check health
    }
"""

TRAITS = {
    "spider_powers": {
        "name": "Spider powers",
        "description": "Sticks to walls, lifts cars",
        "checks": {"health": 2},
    },
    "alien_implant": {
        "name": "Alien implant",
        "description": "Picks up radio and occasionally answers",
        "checks": {"intelligence": 2},
    },
    "cult_following": {
        "name": "Online cult following",
        "description": "Thousands hang on your every post",
        "checks": {"social": 1},
    },

    "best_friend": {
        "name": "Best friend",
        "description": "Someone who always has your back",
        "checks": {"social": 1, "stress": 1},
    },
    # Heirlooms: when a life ends, the next character inherits one, picked
    # by the stat the last character was best at (see HEIRLOOMS in constants.py).
    "heirloom_encyclopaedia": {
        "name": "Dusty encyclopaedia",
        "description": "Inherited from a clever ancestor",
        "checks": {"intelligence": 1},
    },
    "heirloom_address_book": {
        "name": "Grandparent's address book",
        "description": "Inherited, full of useful friends",
        "checks": {"social": 1},
    },
    "heirloom_running_shoes": {
        "name": "Lucky running shoes",
        "description": "Inherited from a sporty ancestor",
        "checks": {"health": 1},
    },
    "heirloom_photo_album": {
        "name": "Family photo album",
        "description": "Inherited memories of a happy life",
        "checks": {"happiness": 1},
    },
}
