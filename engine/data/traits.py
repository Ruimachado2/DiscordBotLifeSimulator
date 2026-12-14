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
        "daily": {"money": -2},    # (optional) every day, e.g. running costs
        "categories": {"travel_mishaps": 0.5},  # (optional) these events
                                               # are 50% likelier
    }

Items bought in the shop (/shop; the "shop": True cards in
events/shopping/) are traits whose flag starts with "item_". Activities
(/activity) give some too, like "gym_regular".
"""

from ..types import Trait

TRAITS: dict[str, Trait] = {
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
    # Crumbles, the sentient toaster (events/sentient_toaster/). Adopting it
    # gives a helpful pet; offending it starts a grudge. Either way its
    # events turn up twice as often while the flag lasts.
    "pet_toaster": {
        "name": "Crumbles the pet toaster",
        "description": "A sentient toaster with your back",
        "checks": {"intelligence": 1},
        "categories": {"sentient_toaster": 1},
    },
    "toaster_grudge": {
        "name": "Crumbles' grudge",
        "description": "A toaster is plotting against you",
        "checks": {"stress": -1},
        "categories": {"sentient_toaster": 1},
    },
    # Depression (engine/depression.py): set and lifted by the engine as
    # gloom builds up and wears off. Its roll penalty and daily toll are
    # in constants.py; here it just brings on its own events.
    "depressed": {
        "name": "Depression",
        "description": "Everything feels heavy; good days help it lift",
        "categories": {"depression": 2},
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
    # From activities (/activity).
    "gym_regular": {
        "name": "Gym regular",
        "description": "Knows every machine by name, and every injury by heart",
        "categories": {"fitness": 1.0, "sports_and_competitions": 0.25},
    },
    "course_certificate": {
        "name": "Course certificate",
        "description": "A gold sticker, framed, on the wall",
        "checks": {"intelligence": 1},
    },
    # Items from the shop.
    "item_car": {
        "name": "Second-hand car",
        "description": "Always has a lift to offer; petrol isn't free",
        "checks": {"social": 1},
        "daily": {"money": -2},
        "categories": {"travel_mishaps": 0.5, "dating_disasters": 0.25},
    },
    "item_hot_tub": {
        "name": "Garden hot tub",
        "description": "Melts the stress away; the neighbours have opinions",
        "daily": {"money": -1, "stress": -1},
        "categories": {"neighbours": 0.5},
    },
    "item_gaming_pc": {
        "name": "Gaming PC",
        "description": "Sharpens the mind, swallows the evenings",
        "checks": {"intelligence": 1},
        "daily": {"social": -1},
        "categories": {"internet_fame": 0.5},
    },
    "item_gym": {
        "name": "Gym membership",
        "description": "Stronger every week (when you actually go)",
        "checks": {"health": 1},
        "daily": {"money": -1},
        "categories": {"sports_and_competitions": 0.25},
    },
    "item_season_ticket": {
        "name": "Season ticket",
        "description": "Every match day is a good day, mostly",
        "daily": {"money": -1, "happiness": 1},
        "categories": {"sports_and_competitions": 0.5},
    },
    "item_kitchen": {
        "name": "Fancy kitchen",
        "description": "Cooks like a pro, sets off the smoke alarm",
        "checks": {"happiness": 1},
        "categories": {"food_disasters": 0.5, "family_chaos": 0.25},
    },
}
