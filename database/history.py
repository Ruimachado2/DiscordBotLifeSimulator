"""
What happened each day: the story so far and past events.
"""

import sqlite3

from .connection import connect, current_game


def without_game(row):
    """A row as a dict, without its game_id (callers only see their own game)."""

    result = dict(row)
    result.pop("game_id", None)
    return result


def save_history(
    day, event_id, title, option, votes, dice, outcome, voters=None, fate=False, age=None
):
    with connect() as db:
        db.execute(
            """
            INSERT INTO history
            (game_id, day, event_id, event_title, chosen_option, votes, dice,
             outcome, voters, fate, age)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
            (
                current_game(),
                day,
                event_id,
                title,
                option,
                votes,
                dice,
                outcome,
                voters,
                int(fate),
                age,
            ),
        )


def get_recent_days(since_day):
    """{event_id: last day it happened} for events from since_day on."""

    with connect() as db:
        rows = db.execute(
            "SELECT event_id, MAX(day) FROM history WHERE game_id = ? AND day >= ? "
            "AND event_id IS NOT NULL GROUP BY event_id",
            (current_game(), since_day),
        ).fetchall()
        return dict(rows)


def get_life_history():
    """Every decision of the current life, oldest first."""

    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute(
            "SELECT * FROM history WHERE game_id = ? ORDER BY id", (current_game(),)
        ).fetchall()
        return [without_game(row) for row in rows]


def get_past_events():
    """Every (event_id, event_title) that has happened so far."""

    with connect() as db:
        return db.execute(
            "SELECT DISTINCT event_id, event_title FROM history WHERE game_id = ?",
            (current_game(),),
        ).fetchall()


def count_events(event_ids):
    """How many times any of these events happened in the current life."""

    ids = list(event_ids)

    if not ids:
        return 0

    with connect() as db:
        return db.execute(
            f"SELECT COUNT(*) FROM history WHERE game_id = ? AND event_id IN ({', '.join('?' * len(ids))})",
            (current_game(), *ids),
        ).fetchone()[0]


def get_history():
    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute(
            "SELECT * FROM history WHERE game_id = ? ORDER BY id DESC LIMIT 10",
            (current_game(),),
        ).fetchall()
        return [without_game(row) for row in rows]
