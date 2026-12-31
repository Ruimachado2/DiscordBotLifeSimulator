"""
What happened each day: the story so far and past events.
"""

import sqlite3

from .connection import as_it_is, connect, copy_rows, current_game, remembered


def without_game(row):
    """A row as a dict, without its game_id (callers only see their own game)."""

    result = dict(row)
    result.pop("game_id", None)
    return result


def save_history(
    day,
    event_id,
    title,
    option,
    votes,
    dice,
    outcome,
    voters=None,
    fate=False,
    age=None,
    option_key=None,
):
    with connect() as db:
        db.execute(
            """
            INSERT INTO history
            (game_id, day, event_id, event_title, chosen_option, votes, dice,
             outcome, voters, fate, age, option_key)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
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
                option_key,
            ),
        )


@remembered(dict)
def get_recent_days(since_day):
    """{event_id: last day it happened} for events from since_day on."""

    with connect() as db:
        rows = db.execute(
            "SELECT event_id, MAX(day) FROM history WHERE game_id = ? AND day >= ? "
            "AND event_id IS NOT NULL GROUP BY event_id",
            (current_game(), since_day),
        ).fetchall()
        return dict(rows)


@remembered(as_it_is)
def has_happened(event_id, option_key=None, outcomes=None, since_day=None):
    """
    Whether this event happened in the current life: with this option
    picked (its key), with one of these outcomes (names as saved, like
    "High success"), and on or after since_day. Leave a part out to not mind.
    """

    query = "SELECT 1 FROM history WHERE game_id = ? AND event_id = ?"
    values = [current_game(), event_id]

    if option_key is not None:
        query += " AND option_key = ?"
        values.append(option_key)

    if outcomes:
        query += f" AND outcome IN ({', '.join('?' * len(outcomes))})"
        values.extend(outcomes)

    if since_day is not None:
        query += " AND day >= ?"
        values.append(since_day)

    with connect() as db:
        return db.execute(query + " LIMIT 1", values).fetchone() is not None


def last_outcome(event_id, option_key):
    """How it went the last time this option of the event was picked, or None."""

    with connect() as db:
        row = db.execute(
            "SELECT outcome FROM history WHERE game_id = ? AND event_id = ? AND option_key = ? "
            "ORDER BY id DESC LIMIT 1",
            (current_game(), event_id, option_key),
        ).fetchone()

    return row[0] if row else None


@remembered(copy_rows)
def get_days_by_outcome(outcomes, up_to_day):
    """The channel's own picks up to a day that ended in one of these outcomes, oldest first."""

    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute(
            "SELECT day, event_id, event_title, chosen_option, outcome, age FROM history "
            f"WHERE game_id = ? AND day <= ? AND fate = 0 AND outcome IN ({', '.join('?' * len(outcomes))}) "
            "ORDER BY id",
            (current_game(), up_to_day, *outcomes),
        ).fetchall()
        return [dict(row) for row in rows]


def get_life_history():
    """Every decision of the current life, oldest first."""

    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute(
            "SELECT * FROM history WHERE game_id = ? ORDER BY id", (current_game(),)
        ).fetchall()
        return [without_game(row) for row in rows]


def get_life_decisions():
    """
    What achievements count from every decision of the current life, oldest
    first, as (day, event_id, age, votes, voters, dice, fate). Much quicker
    than get_life_history(), which builds a dict of every column.
    """

    with connect() as db:
        return db.execute(
            "SELECT day, event_id, age, votes, voters, dice, fate "
            "FROM history WHERE game_id = ? ORDER BY id",
            (current_game(),),
        ).fetchall()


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


@remembered(copy_rows)
def get_history():
    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute(
            "SELECT * FROM history WHERE game_id = ? ORDER BY id DESC LIMIT 10",
            (current_game(),),
        ).fetchall()
        return [without_game(row) for row in rows]
