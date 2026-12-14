"""
Moodlets: the last day each of the character's moods lasts. The mood
itself is a flag on the character (mood_...); this table only remembers
when it wears off.
"""

from .connection import connect, current_game


def get_moodlets():
    """The character's moods as {flag: last day}."""

    with connect() as db:
        rows = db.execute(
            "SELECT flag, until_day FROM moodlets WHERE game_id = ?", (current_game(),)
        ).fetchall()

    return dict(rows)


def set_moodlet(flag, until_day):
    """Start a mood, or make it last longer, until the end of until_day."""

    with connect() as db:
        db.execute(
            "INSERT OR REPLACE INTO moodlets (game_id, flag, until_day) VALUES (?, ?, ?)",
            (current_game(), flag, until_day),
        )


def drop_moodlet(flag):
    with connect() as db:
        db.execute("DELETE FROM moodlets WHERE game_id = ? AND flag = ?", (current_game(), flag))
