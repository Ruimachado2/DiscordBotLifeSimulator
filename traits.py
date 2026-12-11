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
}
