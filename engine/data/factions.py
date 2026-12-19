"""
Factions: groups in town that remember how the character treated them.
Standing goes from REP_MIN to REP_MAX and starts at 0 each life
(engine/factions.py keeps it).

Standing changes two ways:
    - any card in one of a faction's folders ("categories") moves it by
      the outcome: up on a success, down on a failure, twice as much on
      a natural 1 or 20. A card can name its faction with "faction":
      "cult" instead (or "faction": None to stay out of it).
    - an option's "sets" / "failure_sets" can change it on purpose:
      "rep": {"frogs": "+2", "council": "-1"}.

Cards can then ask for a standing: "conditions": {"rep": {"frogs":
{"min": 4}}}. Faction cards in events/factions/ use that for friendly
visits (standing STANDING_TO_BE_FRIENDLY or more) and trouble (STANDING_TO_BE_HOSTILE or less).

    "key": {
        "name": "Shown to players",
        "emoji": "🐸",
        "categories": ["frog"],      # folders whose cards move standing
        "words": {...},              # what each standing is called
    }
"""

from ..types import Faction

FACTIONS: dict[str, Faction] = {
    "vampires": {
        "name": "The Vampires",
        "emoji": "🧛",
        "categories": ["vampire"],
    },
    "frogs": {
        "name": "The Frogs",
        "emoji": "🐸",
        "categories": ["frog"],
    },
    "council": {
        "name": "The Council",
        "emoji": "📋",
        "categories": ["bureaucracy"],
    },
    "neighbours": {
        "name": "The Neighbours",
        "emoji": "🏡",
        "categories": ["neighbours"],
    },
    "appliances": {
        "name": "The Appliances",
        "emoji": "🍞",
        "categories": ["sentient_toaster", "inventions"],
    },
    # Bodybuilders at the gym: whacky but kind. Only gym members meet them
    # (their cards need the item_gym flag), in events/gym_chads/.
    "gym_chads": {
        "name": "The Gym Chads",
        "emoji": "💪",
        "categories": ["gym_chads"],
    },
    "cult": {
        "name": "The Cult of the Lesser Llama",
        "emoji": "🦙",
        "categories": [],
    },
    # A petty goddess with an altar in the woods (events/altar/). Standing
    # is her favour: offerings raise it, boons spend it, and smashing her
    # altar brings worse and worse wrath. Altar cards set "faction": None
    # and change it on purpose with "rep".
    "goddess": {
        "name": "Grizelda, Goddess of Small Grudges",
        "emoji": "🗿",
        "categories": ["altar"],
    },
}

REP_MIN = -10
REP_MAX = 10

# Standing at or above STANDING_TO_BE_FRIENDLY brings friendly visits; at or below
# STANDING_TO_BE_HOSTILE, trouble (cards in events/factions/).
STANDING_TO_BE_FRIENDLY = 4
STANDING_TO_BE_HOSTILE = -4

# What a standing is called, from the lowest up: the first entry whose
# number is at or above the standing.
REP_WORDS = [
    (-7, "Sworn enemy"),
    (-4, "Hated"),
    (-1, "Disliked"),
    (0, "Unknown"),
    (3, "Liked"),
    (REP_MAX - 1, "Trusted"),
    (REP_MAX, "Honoured"),
]
