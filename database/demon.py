"""
The mischievous demon: the last day the character's life had a big
change, which decides when Pib moves in (engine/demon.py). Whether he's
there is a flag on the character (demon_haunting).
"""

from .connection import connect, current_game


def get_last_change():
    """The day of the last big change in this life, or None if none was saved yet."""

    with connect() as db:
        row = db.execute(
            "SELECT last_change FROM demon WHERE game_id = ?", (current_game(),)
        ).fetchone()

    return row[0] if row else None


def set_last_change(day):
    with connect() as db:
        db.execute(
            "INSERT OR REPLACE INTO demon (game_id, last_change) VALUES (?, ?)",
            (current_game(), day),
        )
