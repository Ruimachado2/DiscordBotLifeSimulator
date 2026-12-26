"""
Real-world dates: the season (which weights some categories), the
day's omen and crazy days. TODAY overrides the date (the offline
tester sets it).
"""

import random
from datetime import date

from .data import crazy_days, omens, seasons
from .data.constants import WILD_MARK
from .past import happened_in_last_days
from .types import Character, CrazyDay, DateRule, Modifier, Omen, Season

# The real date, for seasons and date omens. The offline tester sets it
# so a run can be replayed on another day; None means today.
TODAY: date | None = None


def today() -> date:
    return TODAY or date.today()


def current_season(day: date | None = None) -> Season | None:
    """The season of the real-world date (see data/seasons.py), or None."""

    day = day or today()
    return next((s for s in seasons.SEASONS if s["when"](day)), None)


def is_date(rule: DateRule, day: date) -> bool:
    """Does the day fit a (month, day, weekday) rule? None matches any."""

    month, day_of_month, weekday = rule
    return (
        (month is None or day.month == month)
        and (day_of_month is None or day.day == day_of_month)
        and (weekday is None or day.weekday() == weekday)
    )


def flag_omen(character: Character, day: date | None = None) -> Omen | None:
    """The date omen that's only for this character (a witch on Friday the 13th)."""

    flags = character.get("flags", [])
    return next(
        (
            omen
            for rule, flag, omen in omens.FLAG_DATE_OMENS
            if flag in flags and is_date(rule, day or today())
        ),
        None,
    )


def omen_for(character: Character, day: date | None = None) -> Omen | None:
    """
    Today's omen, or None. Special dates always have theirs, then one
    earned by yesterday's event (EARNED_OMENS); otherwise it's drawn from
    the life's fate seed and the day, so it's the same every time it's
    asked (and in a replay).
    """

    # Check for date omens first, a flag's own ahead of everybody's.
    game_day = day or today()
    own = flag_omen(character, game_day)

    if own:
        return own

    for rule, omen in omens.DATE_OMENS:
        if is_date(rule, game_day):
            return omen

    # An omen earned yesterday (a natural 20 that made a rainbow...).
    for earned in omens.EARNED_OMENS:
        if happened_in_last_days(earned["after"], character, 1):
            return omen_by_id(earned["omen"])

    # If no date omen, draw one from the fate seed and the day.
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

    game_day = day or today()

    for (crazy_month, crazy_date_day, crazy_weekday), crazy in crazy_days.CRAZY_DATES:
        if (
            (crazy_month is None or game_day.month == crazy_month)
            and (crazy_date_day is None or game_day.day == crazy_date_day)
            and (crazy_weekday is None or game_day.weekday() == crazy_weekday)
        ):
            return crazy

    if random.Random(f"{seed}:crazy:{game_day.isoformat()}").random() < crazy_days.CRAZY_DAY_CHANCE:
        return crazy_days.CRAZY_DAY

    return None


def omen_by_id(omen_id: str) -> Omen | None:
    every = omens.OMENS + [omen for _, omen in omens.DATE_OMENS]
    every += [omen for _, _, omen in omens.FLAG_DATE_OMENS]
    return next((omen for omen in every if omen["id"] == omen_id), None)


def omen_modifiers(omen: Omen | None) -> list[Modifier]:
    if not omen:
        return []
    wild = f"{WILD_MARK} " if omen.get("wild") else ""
    return [(f"{wild}{omen['emoji']} {omen['name']}", omen["modifier"])]
