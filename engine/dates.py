"""
Real-world dates: the season (which weights some categories), the
day's omen and crazy days. TODAY overrides the date (the offline
tester sets it).
"""

import random
from datetime import date

from .data import crazy_days, omens, seasons
from .data.constants import WILD_MARK
from .types import Character, CrazyDay, Modifier, Omen, Season

# The real date, for seasons and date omens. The offline tester sets it
# so a run can be replayed on another day; None means today.
TODAY: date | None = None


def today() -> date:
    return TODAY or date.today()


def current_season(day: date | None = None) -> Season | None:
    """The season of the real-world date (see data/seasons.py), or None."""

    day = day or today()
    return next((s for s in seasons.SEASONS if s["when"](day)), None)


def omen_for(character: Character, day: date | None = None) -> Omen | None:
    """
    Today's omen, or None. Special dates always have theirs; otherwise
    it's drawn from the life's fate seed and the day, so it's the same
    every time it's asked (and in a replay).
    """

    day = day or today()

    for (month, date_day, weekday), omen in omens.DATE_OMENS:
        if (
            (month is None or day.month == month)
            and (date_day is None or day.day == date_day)
            and (weekday is None or day.weekday() == weekday)
        ):
            return omen

    draw = random.Random(f"{character.get('fate_seed', 0)}:omen:{character['day']}")

    if draw.random() < omens.OMEN_CHANCE:
        weights = [omen.get("weight", 1) for omen in omens.OMENS]
        return draw.choices(omens.OMENS, weights)[0]

    return None


def crazy_day(day: date | None = None, seed: object = "") -> CrazyDay | None:
    """
    The crazy day this date is (see data/crazy_days.py), or None. Special
    dates always are; any other date is drawn from the date and the
    seed (the bot uses its channel), so the answer never changes.
    """

    day = day or today()

    for (month, date_day, weekday), crazy in crazy_days.CRAZY_DATES:
        if (
            (month is None or day.month == month)
            and (date_day is None or day.day == date_day)
            and (weekday is None or day.weekday() == weekday)
        ):
            return crazy

    if random.Random(f"{seed}:crazy:{day.isoformat()}").random() < crazy_days.CRAZY_DAY_CHANCE:
        return crazy_days.CRAZY_DAY

    return None


def omen_by_id(omen_id: str) -> Omen | None:
    every = omens.OMENS + [omen for _, omen in omens.DATE_OMENS]
    return next((omen for omen in every if omen["id"] == omen_id), None)


def omen_modifiers(omen: Omen | None) -> list[Modifier]:
    if not omen:
        return []
    wild = f"{WILD_MARK} " if omen.get("wild") else ""
    return [(f"{wild}{omen['emoji']} {omen['name']}", omen["modifier"])]
