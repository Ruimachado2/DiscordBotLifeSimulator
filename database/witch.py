"""
The witch's stolen powers (engine/witch.py): who the "turn them into a
frog" option was aimed at, for each day and card.
"""

from .connection import connect, current_game


def get_frog_target(day, event_id):
    """The saved target ("" for a stranger), or None if none was picked yet."""

    with connect() as db:
        row = db.execute(
            "SELECT role FROM frog_targets WHERE game_id = ? AND day = ? AND event_id = ?",
            (current_game(), day, event_id),
        ).fetchone()

    return row[0] if row else None


def save_frog_target(day, event_id, role):
    with connect() as db:
        db.execute(
            "INSERT OR REPLACE INTO frog_targets (game_id, day, event_id, role) "
            "VALUES (?, ?, ?, ?)",
            (current_game(), day, event_id, role),
        )
