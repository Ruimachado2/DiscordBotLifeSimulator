"""
When polls open and close: the hours for each pace (/pace), crazy days,
and the next change-over.
"""

from datetime import datetime, timedelta

import engine

# The first poll of the day is posted at this hour (the computer's local
# time). With a faster pace (/pace), the others are spread evenly
# through the day from there: 2 a day is 01:00 and 13:00.
POST_HOUR = 1


PACES = (1, 2, 3)

# The pace of a new game, until an admin uses /pace.
DEFAULT_PACE = 2


# On a crazy day (engine.crazy_day) there's also a poll at each of these
# hours, so a new one every 2 hours while people are awake. The last one
# closes at the next day's POST_HOUR, which is always a change-over.
CRAZY_HOURS = tuple(range(9, 24, 2))


# The weekly recap is posted on this day at this hour (local time).
RECAP_DAY = "sun"
RECAP_HOUR = 18


def current_pace(state):
    """The game's polls a day (an old pace beyond PACES is capped)."""

    return min(state["pace"] or DEFAULT_PACE, max(PACES))


def crazy_on(day, state):
    """The crazy day this date is for the game (see engine.crazy_day), or None."""

    return engine.crazy_day(day, seed=state["channel_id"] or "")


def poll_hours(pace, crazy=False):
    """The hours of the day polls change over at, for this many a day."""

    hours = {(POST_HOUR + k * 24 // pace) % 24 for k in range(pace)}

    if crazy:
        hours |= set(CRAZY_HOURS)

    return sorted(hours)


def hours_on(day, state):
    """The change-over hours on this date, crazy days included."""

    return poll_hours(current_pace(state), crazy=bool(crazy_on(day, state)))


def is_change_over(now, state):
    """Whether this (on the hour) local time is a poll change-over."""

    return now.hour in hours_on(now.date(), state)


def next_tick(state, now=None):
    """When the next poll change-over is (an aware local datetime)."""

    now = now or datetime.now().astimezone()

    for days in range(2):
        day = now + timedelta(days=days)

        for hour in hours_on(day.date(), state):
            when = day.replace(hour=hour, minute=0, second=0, microsecond=0)

            if when > now:
                return when

    return now + timedelta(days=1)


def crazy_hours_text():
    """The crazy-day schedule in words, e.g. "every 2 hours from 09:00 until 01:00"."""

    step = CRAZY_HOURS[1] - CRAZY_HOURS[0]
    return f"every {step} hours from {CRAZY_HOURS[0]:02d}:00 until {POST_HOUR:02d}:00"
