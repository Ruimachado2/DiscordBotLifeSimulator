"""
The freak death the character narrowly missed, which may come back (engine/mishaps.py).
"""

from .connection import connect, current_game


def set_close_shave(cause, day):
    """Remember what nearly ended the life (only the latest one)."""

    with connect() as db:
        db.execute(
            "INSERT OR REPLACE INTO close_shaves (game_id, cause, day) VALUES (?, ?, ?)",
            (current_game(), cause, day),
        )


def get_close_shave():
    """The death the character last missed, or None."""

    with connect() as db:
        row = db.execute(
            "SELECT cause FROM close_shaves WHERE game_id = ?", (current_game(),)
        ).fetchone()

    return row[0] if row else None
