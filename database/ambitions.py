"""
The steps of each life ambition the character has ticked off (engine/ambitions.py).
"""

from .connection import connect, current_game


def get_ambition_steps(ambition):
    """The steps done so far, as {step number: day}."""

    with connect() as db:
        rows = db.execute(
            "SELECT step, day FROM ambition_steps WHERE game_id = ? AND ambition = ?",
            (current_game(), ambition),
        ).fetchall()

    return dict(rows)


def add_ambition_step(ambition, step, day):
    with connect() as db:
        db.execute(
            "INSERT OR IGNORE INTO ambition_steps (game_id, ambition, step, day) VALUES (?, ?, ?, ?)",
            (current_game(), ambition, step, day),
        )
