"""
Lasting marks: how far choices have moved each stat's resting point
(engine/marks.py).
"""

from .connection import connect, current_game


def get_marks():
    """{stat: (progress towards the next mark, shift of the resting point)}."""

    with connect() as db:
        rows = db.execute(
            "SELECT stat, progress, shift FROM marks WHERE game_id = ?", (current_game(),)
        ).fetchall()

    return {stat: (progress, shift) for stat, progress, shift in rows}


def set_mark(stat, progress, shift):
    with connect() as db:
        db.execute(
            "INSERT OR REPLACE INTO marks (game_id, stat, progress, shift) VALUES (?, ?, ?, ?)",
            (current_game(), stat, progress, shift),
        )
