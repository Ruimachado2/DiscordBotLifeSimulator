"""
The recurring cast: people who keep coming back into a life, like a
rival, a nosy neighbour, an odd mentor and an ex. Each life gets its
own names for them when it starts, but the character only knows them
once a card has introduced them.

Cards use them with placeholders ({rival}, {neighbour}, {mentor}, {ex})
and need a "cast" condition on that person:
    {"cast": {"rival": "unmet"}}          not met yet (an introduction)
    {"cast": {"rival": "met"}}            met (and not gone)
    {"cast": {"rival": {"max": -4}}}      met, and how they feel about
                                          the character (-5 to 5)
and change how the person feels with "sets":
    {"cast": {"rival": "+1"}}   likes the character more (meets them first
                                if needed); "-2" likes them less
    {"cast": {"rival": "gone"}} leaves the character's life for good
    {"cast": {"rival": "friend"}} becomes the best friend (give the
                                "best_friend" flag too), keeping their name

An option on a card that features someone gets a roll bonus from how
they feel (OPINION_ROLL: a fan helps, a grudge gets in the way).

    "role": {
        "title": "rival",              how players see them ("Derek, your rival")
        "emoji": "😈",
        "names": [...],                (optional) names to pick from, instead
                                       of the usual PEOPLE_NAMES
    }

The ex is special: whenever a partner leaves, they become the ex (and
already met, with a grudge of EX_OPINION).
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
}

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
OPINION_ROLL = 2

# How an ex feels on the day the partner leaves.
EX_OPINION = -1
