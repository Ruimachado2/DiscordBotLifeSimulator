"""
When polls open and close: the hours for each pace (/pace) and the
next change-over.
"""

from datetime import datetime, timedelta


# The first poll of the day is posted at this hour (the computer's local
# time). With a faster pace (/pace), the others are spread evenly
# through the day from there.
POST_HOUR = 9


PACES = (1, 2, 3, 4)


# The weekly recap is posted on this day at this hour (local time).
RECAP_DAY = "sun"
RECAP_HOUR = 18


def poll_hours(pace):
    """The hours of the day polls change over at, for this many a day."""

    return sorted((POST_HOUR + k * 24 // pace) % 24 for k in range(pace))


def next_tick(pace, now=None):
    """When the next poll change-over is (an aware local datetime)."""

    now = now or datetime.now().astimezone()
    hours = poll_hours(pace)

    for days in range(2):
        for hour in hours:
            when = (now + timedelta(days=days)).replace(
                hour=hour, minute=0, second=0, microsecond=0
            )

            if when > now:
                return when

    return now + timedelta(days=1)
