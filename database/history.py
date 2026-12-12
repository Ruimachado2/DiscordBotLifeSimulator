"""
What happened each day: the story so far and past events.
"""

import sqlite3

from .connection import connect


def save_history(
    day, event_id, title, option, votes, dice, outcome, voters=None, fate=False, age=None
):
    with connect() as db:
        db.execute(
            """
            INSERT INTO history
            (day, event_id, event_title, chosen_option, votes, dice, outcome,
             voters, fate, age)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
            (day, event_id, title, option, votes, dice, outcome, voters, int(fate), age),
        )


def get_life_history():
    """Every decision of the current life, oldest first."""

    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute("SELECT * FROM history ORDER BY id").fetchall()
        return [dict(row) for row in rows]


def get_past_events():
    """Every (event_id, event_title) that has happened so far."""

    with connect() as db:
        return db.execute("""
            SELECT DISTINCT event_id, event_title FROM history
        """).fetchall()


def get_history():
    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute("""
            SELECT * FROM history ORDER BY id DESC LIMIT 10
        """).fetchall()
        return [dict(row) for row in rows]
