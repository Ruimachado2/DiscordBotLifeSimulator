"""
What's on the character's mind: the last day of each thought being dwelt
on (engine/thoughts.py). The thought itself is a think_ flag.
"""

from .connection import connect, current_game


def get_thought_days():
    """The thoughts being dwelt on as {flag: last day}."""

    with connect() as db:
        rows = db.execute(
            "SELECT thought, until_day FROM thoughts WHERE game_id = ?", (current_game(),)
        ).fetchall()

    return dict(rows)


def set_thought(flag, until_day):
    with connect() as db:
        db.execute(
            "INSERT OR REPLACE INTO thoughts (game_id, thought, until_day) VALUES (?, ?, ?)",
            (current_game(), flag, until_day),
        )


def drop_thought(flag):
    with connect() as db:
        db.execute("DELETE FROM thoughts WHERE game_id = ? AND thought = ?", (current_game(), flag))
