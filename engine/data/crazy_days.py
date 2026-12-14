"""
Crazy days: the Discord bot runs a poll every couple of hours instead of
its usual pace (the hours are in game/schedule.py). The engine uses
these (engine/dates.py); edit the lists here to add more.
"""

from ..types import CrazyDay, DateRule

# Some dates are always crazy: (month, day or None, weekday or None), as
# in DATE_OMENS (data/omens.py). Any other date is crazy by chance,
# CRAZY_DAY_CHANCE of the time (drawn from the date, so it's the same
# however often it's asked and can be announced the day before).

CRAZY_DAY_CHANCE = 1 / 30

CRAZY_DAY: CrazyDay = {
    "id": "random",
    "emoji": "🌀",
    "name": "Crazy Day",
    "text": "The universe has had too much coffee.",
}

CRAZY_DATES: list[tuple[DateRule, CrazyDay]] = [
    (
        (None, 13, 4),
        {
            "id": "friday_13th",
            "emoji": "🔪",
            "name": "Friday the 13th",
            "text": "Bad luck comes thick and fast.",
        },
    ),
    (
        (10, 31, None),
        {
            "id": "halloween",
            "emoji": "🎃",
            "name": "Halloween",
            "text": "The spirits won't sit still.",
        },
    ),
    (
        (12, 31, None),
        {
            "id": "new_years_eve",
            "emoji": "🥳",
            "name": "New Year's Eve",
            "text": "One last wild day before the year is out.",
        },
    ),
    (
        (4, 1, None),
        {
            "id": "april_fools",
            "emoji": "🤡",
            "name": "April Fools' Day",
            "text": "Nothing is quite what it seems.",
        },
    ),
]
