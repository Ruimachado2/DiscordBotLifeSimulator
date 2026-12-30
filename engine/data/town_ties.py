"""
A town that moves without you (engine/town_ties.py): the recurring cast
make friends, fall out and court each other.

TOWN_FOLK are cast roles with a fixed name (never family, never a
goose, and not the dog lawyer or the imaginary friend). Cards use {pal_a}/{pal_b}, {feud_a}/{feud_b} and
{couple_a}/{couple_b}, with {"town": {"feud": {"min": 1}}} conditions.
"""

TOWN_FOLK = (
    "neighbour",
    "mentor",
    "scientist",
    "dragon",
    "alien",
    "lifter",
    "postie",
    "cook",
    "librarian",
    "baker",
    "vampire",
    "vendor",
    "fixer",
    "magician",
)

TOWN_NEWS_CHANCE = 0.12
TOWN_TIES_MAX = 6

# How likely each new tie is between two people who have none.
NEW_TIE_WEIGHTS = {"pal": 5, "feud": 4, "couple": 2}

# Placeholders each kind of tie fills in cards.
TIE_PLACEHOLDERS = {"pal": "pal", "feud": "feud", "couple": "couple"}

NEW_TIE_NEWS = {
    "pal": (
        "{a} and {b} have been seen sharing a flask. They're thick as thieves now.",
        "{a} and {b} have started a club with two members and strict rules.",
    ),
    "feud": (
        "{a} and {b} have fallen out over a hedge. It isn't either of their hedges.",
        "{a} has stopped saying good morning to {b}. Loudly.",
    ),
    "couple": (
        "{a} and {b} were spotted holding hands behind the post office.",
        "{a} has been leaving flowers on {b}'s step. The whole street knows.",
    ),
}

# What happens to a tie: (what it becomes, or None, and the news).
CHANGED_TIE_NEWS = {
    "pal": ("feud", "{a} and {b} are no longer speaking. It was about a casserole dish."),
    "feud": (None, "{a} and {b} have made it up. Somebody baked."),
    "couple": ("feud", "{a} and {b} have split up. One of them is keeping the deckchairs."),
}
