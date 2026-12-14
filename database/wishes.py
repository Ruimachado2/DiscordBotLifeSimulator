"""
Wants and fears: the character's current ones, and how earlier ones in
this life ended (for achievements). kind is "want" or "fear".
"""

from collections import Counter

from .connection import connect, current_game


def get_wishes():
    """The current want and fear, as {kind: (wish id, last day)}."""

    with connect() as db:
        rows = db.execute(
            "SELECT kind, wish, until_day FROM wishes WHERE game_id = ? AND outcome IS NULL",
            (current_game(),),
        ).fetchall()

    return {kind: (wish, until_day) for kind, wish, until_day in rows}


def start_wish(kind, wish, until_day):
    with connect() as db:
        db.execute(
            "INSERT INTO wishes (game_id, kind, wish, until_day) VALUES (?, ?, ?, ?)",
            (current_game(), kind, wish, until_day),
        )


def end_wish(kind, outcome):
    """End the current want or fear: granted, missed, came_true, conquered or faded."""

    with connect() as db:
        db.execute(
            "UPDATE wishes SET outcome = ? WHERE game_id = ? AND kind = ? AND outcome IS NULL",
            (outcome, current_game(), kind),
        )


def wish_outcomes():
    """How this life's wants and fears ended, as a Counter of outcomes."""

    with connect() as db:
        rows = db.execute(
            "SELECT outcome FROM wishes WHERE game_id = ? AND outcome IS NOT NULL",
            (current_game(),),
        ).fetchall()

    return Counter(outcome for (outcome,) in rows)
