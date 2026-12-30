"""
Spreading disasters (engine/disasters.py has the rules): small trouble
that grows every night until someone deals with it, like fire spreading
through a Spelunky level.

A card starts one with its flag in sets: {"flags": ["disaster_fire"]}.
While the flag is set the disaster has a level, from 1 up to the number
of places in "spreads_to". Every night:
    - it costs "daily" times its level (an upkeep line)
    - with SPREAD_CHANCE it spreads one level, to the next place
    - past its last place, the "finale" happens and it's over
Cards deal with it with "-disaster_<id>" (its own cards are in
events/disasters/, drawn much more often while it burns), and make it
worse with the flag "spread_<id>" (+1 level, used up at once).

A fire and a flood at the same time put each other out.

    "id": {
        "name": "Shown to players",
        "emoji": "🔥",
        "spreads_to": ["the kitchen", ...],   # one place per level
        "daily": {"stress": 1},               # per level, every night
        "finale": "What happens when it's everywhere",
        "finale_changes": {"money": -60},     # stat changes at the end
        "finale_sets": {"living": "parents"}, # (optional) other changes
        "finale_flags": ["..."],              # (optional) flags given
        "needs": "item_car",                  # (optional) a flag it can't
    }                                         #  happen without: lose that and
                                              #  the trouble simply ends

The car and the house (events/car/, events/house/) work the same way:
trouble that gets worse until it's put right.
"""

from ..types import Disaster

DISASTERS: dict[str, Disaster] = {
    "fire": {
        "name": "The fire",
        "emoji": "🔥",
        "spreads_to": [
            "the kitchen",
            "the living room",
            "the stairs",
            "the bedrooms",
            "the roof",
        ],
        "daily": {"stress": 2, "money": -2},
        "finale": "The house burns down. Everyone's fine, but home is a pile of ash, and it's back to living with your parents",
        "finale_changes": {"money": -40, "happiness": -15, "stress": 15},
        "finale_sets": {"living": "parents"},
    },
    "flood": {
        "name": "The flood",
        "emoji": "🌊",
        "spreads_to": [
            "the bathroom",
            "the hallway",
            "the downstairs",
            "next door's cellar",
            "the whole street",
        ],
        "daily": {"stress": 1, "health": -1, "money": -1},
        "finale": "The whole street is under water. You row to the shops for a month, and the insurance company stops answering",
        "finale_changes": {"money": -50, "health": -10, "stress": 10},
    },
    "snails": {
        "name": "The snails",
        "emoji": "🐌",
        "spreads_to": [
            "the garden",
            "the kitchen cupboards",
            "the sofa",
            "the bed",
            "everything",
        ],
        "daily": {"happiness": -1, "social": -1},
        "finale": "The snails have won. They live here now. You are allowed to stay, as long as you're quiet",
        "finale_changes": {"happiness": -15, "social": -10},
        "finale_flags": ["ruled_by_snails"],
    },
    "rumour": {
        "name": "The rumour",
        "emoji": "🗣️",
        "spreads_to": [
            "the neighbours",
            "work",
            "the family",
            "the whole town",
            "the internet",
        ],
        "daily": {"social": -1, "stress": 1},
        "finale": "Everyone has heard the rumour. Nobody remembers what it was, only that it was about you",
        "finale_changes": {"social": -20, "stress": 10},
        "finale_flags": ["infamous"],
    },
    "car": {
        "name": "The car trouble",
        "emoji": "🚗",
        "needs": "item_car",
        "spreads_to": ["a worrying rattle", "a loud clank", "the brakes", "the engine"],
        "daily": {"stress": 1},
        "finale": "The car gives up in the middle of the high street and is towed away. It isn't coming back",
        "finale_changes": {"money": -20, "stress": 10, "happiness": -8},
        "finale_flags": ["-item_car"],
    },
    "damp": {
        "name": "The damp patch",
        "emoji": "🍄",
        "needs": "home_owner",
        "spreads_to": [
            "the corner of the bathroom",
            "the bedroom wall",
            "the living room",
            "the whole ground floor",
        ],
        "daily": {"happiness": -1},
        "finale": "The damp takes the whole ground floor. Replacing it all costs a fortune, and the smell stays",
        "finale_changes": {"money": -40, "health": -8, "happiness": -8},
    },
    "roof": {
        "name": "The roof",
        "emoji": "🏚️",
        "needs": "home_owner",
        "spreads_to": ["one loose tile", "the loft", "the upstairs ceiling", "the bedroom"],
        "daily": {"stress": 1},
        "finale": "The bedroom ceiling comes down, followed by the loft and a very surprised pigeon. The repair bill is enormous",
        "finale_changes": {"money": -60, "stress": 12, "happiness": -8},
    },
}

# The chance a disaster spreads one level each night.
SPREAD_CHANCE = 0.45

# Two of these at once put each other out.
DISASTERS_THAT_CANCEL_OUT = ("fire", "flood")
