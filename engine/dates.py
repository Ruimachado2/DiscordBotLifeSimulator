"""
Real-world dates: the season (which weights some categories) and the
day's omen. TODAY overrides the date (the offline tester sets it).
"""

import random
from datetime import date

from .data import flavour


# The real date, for seasons and date omens. The offline tester sets it
# so a run can be replayed on another day; None means today.
TODAY = None


def today():
    return TODAY or date.today()


def current_season(day=None):
    """The season of the real-world date (see data/flavour.py), or None."""

    day = day or today()
    return next((s for s in flavour.SEASONS if s["when"](day)), None)


def omen_for(character, day=None):
    """
    Today's omen, or None. Special dates always have theirs; otherwise
    it's drawn from the life's fate seed and the day, so it's the same
    every time it's asked (and in a replay).
    """

    day = day or today()

    for (month, date_day, weekday), omen in flavour.DATE_OMENS:
        if ((month is None or day.month == month)
                and (date_day is None or day.day == date_day)
                and (weekday is None or day.weekday() == weekday)):
            return omen

    draw = random.Random(f"{character.get('fate_seed', 0)}:omen:"
                         f"{character['day']}")

    if draw.random() < flavour.OMEN_CHANCE:
        return draw.choice(flavour.OMENS)

    return None


def omen_by_id(omen_id):
    every = flavour.OMENS + [omen for _, omen in flavour.DATE_OMENS]
    return next((omen for omen in every if omen["id"] == omen_id), None)


def omen_modifiers(omen):
    if not omen:
        return []
    return [(f"{omen['emoji']} {omen['name']}", omen["modifier"])]
