"""
The recurring cast: people who keep coming back into a life, like a
rival, a nosy neighbour, an odd mentor, an ex, a creepy man in a
bunny suit, a cursed porcelain clown and a crazy scientist. Each life gets its
own names for them when it starts, but the character only knows them
once a card has introduced them.

Cards use them with placeholders ({rival}, {neighbour}, {mentor}, {ex},
{bunny}, {clown}, {hamster}, {tree}, {reporter}, {witch}, {scientist})
and need a "cast" condition on that person:
    {"cast": {"rival": "unmet"}}          not met yet (an introduction)
    {"cast": {"rival": "met"}}            met (and not gone)
    {"cast": {"rival": {"max": -4}}}      met, and how they feel about
                                          the character (-5 to 5)
and change how the person feels with "sets":
    {"cast": {"rival": "+1"}}   likes the character more (meets them first
                                if needed); "-2" likes them less
    {"cast": {"rival": "gone"}} leaves the character's life for good
    {"cast": {"rival": "frog"}} is turned into a frog, also for good
    {"cast": {"rival": "friend"}} becomes the best friend (give the
                                "best_friend" flag too), keeping their name

An option on a card that features someone gets a roll bonus from how
they feel (OPINION_TO_GET_ROLL_POINT: a fan helps, a grudge gets in the way).

    "role": {
        "title": "rival",              how players see them ("Derek, your rival")
        "emoji": "😈",
        "names": [...],                (optional) names to pick from, instead
                                       of the usual PEOPLE_NAMES
    }

The bunny-suit man ("bunny") is only introduced on a gloomy day, and
taunts a depressed character while he's around (BUNNY_ numbers below).

The clown ("clown") is only met at the cursed car boot sale
(events/supernatural/super_car_boot_curse.py). How that goes decides
whether it's a friend (befriended) or a foe (sold on, or a botched
exorcism), or gone for good (a curse properly broken). Its own cards
are events/cast/clown_*.py.

Gerald the hamster ("hamster") is only met by helping him escape. Once
he's a friend (opinion 1 or more) his cards in events/cast/hamster_*.py
bring help.

The talking tree ("tree") is only met when burying the gossiping diary
goes terribly wrong. It grows from the diary and knows far too much
poetry. Its cards are events/cast/tree_*.py.

Gary the reporter ("reporter") stays behind when the diary reporters
leave. He has a big conspiracy about the character and keeps trying to
trick them into admitting it. His cards are events/cast/reporter_*.py.

The crazy scientist ("scientist") turns up at every age with a new
invention. Their cards are events/cast/scientist_*.py.

The witch ("witch") is usually met in her parking space or on the
allotment. Her cards are events/cast/witch_*.py, and one of them can
steal her powers (data/witch.py).

The ex is special: whenever a partner leaves, they become the ex (and
already met, with a grudge of EX_STARTING_OPINION).
"""

from ..types import CastRole

CAST: dict[str, CastRole] = {
    "rival": {
        "title": "rival",
        "emoji": "😈",
    },
    "neighbour": {
        "title": "nosy neighbour",
        "emoji": "🔭",
        "names": [
            "Mrs Pemberton",
            "Mr Okafor",
            "Old Ron",
            "Brenda from Number 9",
            "Colonel Smythe",
            "Auntie Val",
            "Mr Duckworth",
        ],
    },
    "mentor": {
        "title": "mysterious mentor",
        "emoji": "🧙",
        "names": [
            "Professor Quill",
            "Grandmaster Bev",
            "Old Man Fennick",
            "Madame Zeta",
            "Sensei Kevin",
            "Doctor Moth",
        ],
    },
    "ex": {
        "title": "ex",
        "emoji": "💔",
    },
    # Only met on a gloomy day (cards in events/cast/bunny_*.py). Real or
    # imagined? Nobody else ever quite sees him, and no card says.
    "bunny": {
        "title": "creepy man in the bunny suit",
        "emoji": "🐰",
        "names": [
            "Mr Flopsy",
            "Uncle Bunbun",
            "Sir Hopsalot",
            "Barnaby Thump",
            "Mister Nibbles",
            "Big Gary Carrot",
        ],
    },
    # Met only at the cursed car boot sale; friend or foe from there.
    "clown": {
        "title": "cursed porcelain clown",
        "emoji": "🤡",
        "names": [
            "Mr Biscuits",
            "Coco Wobbles",
            "Little Doris",
            "Señor Honk",
            "Professor Pockets",
            "Bobo the Unforgiving",
            "Auntie Custard",
        ],
    },
    # Met only by helping him escape (events/pets_and_animals/hamster_escape.py).
    # Always Gerald. Small, scheming and loyal to whoever opened the door.
    "hamster": {
        "title": "escaped hamster",
        "emoji": "🐹",
        "names": ["Gerald"],
    },
    # Met only when a buried diary grows (events/adolescence/gossiping_diary.py,
    # "Bury it in the garden", natural 1). Dignified, wordy and very rooted.
    "tree": {
        "title": "talking tree",
        "emoji": "🌳",
        "names": [
            "Sir Oakley",
            "Madam Elmira",
            "Old Rootsy",
            "Brian the Beech",
            "Lady Willowby",
            "Reginald Ash",
        ],
    },
    # Met only when one reporter refuses to leave the lawn
    # (events/adolescence/diary_reporters.py, "Admit it was a lie", mild
    # success). Always Gary. Certain that the truth is being hidden.
    "reporter": {
        "title": "conspiracy reporter",
        "emoji": "📰",
        "names": ["Gary"],
    },
    # Lives down the road and never stops inventing (events/cast/scientist_*.py).
    # Their shrink ray is the way into the miniature form.
    "scientist": {
        "title": "crazy scientist",
        "emoji": "🧪",
        "names": [
            "Doctor Fizzwick",
            "Professor Boggle",
            "Doctor Kettering",
            "Professor Sprocket",
            "Doctor Nettlecombe",
            "Professor Zapp",
        ],
    },
    # Met in her parking space or on the allotment. Proud, petty and
    # practical. Her powers can be stolen (data/witch.py).
    "witch": {
        "title": "witch",
        "emoji": "🧹",
        "names": [
            "Agnes Nettle",
            "Old Mother Gristle",
            "Hazel Bramble",
            "Mad Mabel",
            "Widow Thistlewood",
            "Morgana Pugh",
        ],
    },
}

# Whether the character knows someone: not yet, yes, or gone for good.
NOT_MET, MET, GONE = 0, 1, -1
# Gone because they were turned into a frog (engine/witch.py).
FROGGED = -2

# How someone feels about the character goes from -5 (sworn enemy) to 5
# (would die for you). The words for each feeling, from the worst up.
OPINION_MIN, OPINION_MAX = -5, 5
OPINION_WORDS = [
    (-5, "sworn enemy"),
    (-3, "holds a grudge"),
    (-1, "not a fan"),
    (0, "neutral"),
    (1, "warming up"),
    (3, "a big fan"),
    (5, "would die for you"),
]

# The roll bonus on options of a card that features someone: their
# opinion divided by this (rounded towards zero), so -5 gives -2.
OPINION_TO_GET_ROLL_POINT = 2

# How an ex feels on the day the partner leaves.
EX_STARTING_OPINION = -1

# Flags about one particular ex: dropped when somebody new becomes the ex.
EX_FLAGS = ("ex_neighbour",)

# The bunny-suit man taunts a depressed character while he's in their
# life (met and not gone): good days take this much less gloom away
# (engine/depression.py), and the depression's own events (the way out)
# get this penalty on every roll.
BUNNY = "bunny"
BUNNY_RELIEF_CUT = 1
BUNNY_TAUNT_PENALTY = 1
