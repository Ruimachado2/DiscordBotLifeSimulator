"""
Seasons: real-world dates make some kinds of event more likely. Each
season has a test on the date and a weight multiplier per event
category. Cards can also say they only happen in one season ("season":
an id from here). The engine uses these (engine/dates.py).
"""

from ..types import Season

SEASONS: list[Season] = [
    {
        "id": "winter",
        "emoji": "❄️",
        "name": "Deep winter",
        "when": lambda d: d.month in (1, 2) and not (d.month == 2 and 8 <= d.day <= 15),
        "categories": {"home_life": 1.5, "crisis": 1.25},
    },
    {
        "id": "spring",
        "emoji": "🌷",
        "name": "Spring fever",
        "when": lambda d: d.month in (3, 4, 5),
        "categories": {"dating_disasters": 1.5, "pets_and_animals": 1.5, "neighbours": 1.5},
    },
    {
        "id": "spooky",
        "emoji": "🎃",
        "name": "Spooky season",
        "when": lambda d: d.month == 10,
        "categories": {
            "supernatural": 2,
            "werewolf": 2,
            "vampire": 2,
            "zombie": 2,
            "frog": 1.5,
            "alien_abduction": 1.5,
        },
    },
    {
        "id": "valentines",
        "emoji": "💘",
        "name": "Valentine's week",
        "when": lambda d: d.month == 2 and 8 <= d.day <= 15,
        "categories": {"dating_disasters": 3, "relationships": 2},
    },
    {
        "id": "festive",
        "emoji": "🎄",
        "name": "Festive season",
        "when": lambda d: d.month == 12,
        "categories": {
            "family_chaos": 2,
            "relationships": 1.5,
            "home_life": 1.5,
            "food_disasters": 1.5,
        },
    },
    {
        "id": "summer",
        "emoji": "☀️",
        "name": "Summer holidays",
        "when": lambda d: d.month in (7, 8),
        "categories": {"travel_mishaps": 2, "sports_and_competitions": 1.5},
    },
    {
        "id": "back_to_school",
        "emoji": "🎒",
        "name": "Back to school",
        "when": lambda d: d.month == 9,
        "categories": {"school": 2, "college": 2},
    },
]
