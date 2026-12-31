"""
What came of what: which day's choice gave the character something (a
flag, someone's opinion, a booked event), and which days followed from
an earlier one. The rules are in engine/consequences.py.
"""

import sqlite3

from .connection import connect, current_game
from .history import without_game


def set_cause(cause, day, event_id, event_title, option_label, picked_by):
    """Remember that this day's choice brought this about ("flag:famous"), replacing an older cause."""

    with connect() as db:
        db.execute(
            "INSERT OR REPLACE INTO causes "
            "(game_id, cause, day, event_id, event_title, option_label, picked_by) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (current_game(), cause, day, event_id, event_title, option_label, picked_by),
        )


def drop_cause(cause):
    with connect() as db:
        db.execute("DELETE FROM causes WHERE game_id = ? AND cause = ?", (current_game(), cause))


def get_causes():
    """Every cause remembered in this life, as {cause: row}."""

    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute("SELECT * FROM causes WHERE game_id = ?", (current_game(),)).fetchall()
        return {row["cause"]: without_game(row) for row in rows}


def last_time(event_id, option_key=None, outcomes=None):
    """The latest history row of this event (with this option and one of these outcomes), or None."""

    query = "SELECT * FROM history WHERE game_id = ? AND event_id = ?"
    values = [current_game(), event_id]

    if option_key is not None:
        query += " AND option_key = ?"
        values.append(option_key)

    if outcomes:
        query += f" AND outcome IN ({', '.join('?' * len(outcomes))})"
        values.extend(outcomes)

    with connect() as db:
        db.row_factory = sqlite3.Row
        row = db.execute(query + " ORDER BY id DESC LIMIT 1", values).fetchone()
        return without_game(row) if row else None


def add_link(day, event_id, event_title, cause_day, cause_title, cause_option):
    """Record that this day's event followed from an earlier choice."""

    with connect() as db:
        db.execute(
            "INSERT INTO links "
            "(game_id, day, event_id, event_title, cause_day, cause_title, cause_option) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (current_game(), day, event_id, event_title, cause_day, cause_title, cause_option),
        )


def get_links():
    """Every day of this life that followed from an earlier choice, oldest first."""

    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute(
            "SELECT * FROM links WHERE game_id = ? ORDER BY day, rowid", (current_game(),)
        ).fetchall()
        return [without_game(row) for row in rows]


def get_link_days():
    """(day, event_id) of each of those days: cheaper, for counting and checking."""

    with connect() as db:
        return db.execute(
            "SELECT day, event_id FROM links WHERE game_id = ? ORDER BY day, rowid",
            (current_game(),),
        ).fetchall()


def last_link_day():
    """The last day that followed from an earlier choice, or None."""

    with connect() as db:
        return db.execute(
            "SELECT MAX(day) FROM links WHERE game_id = ?", (current_game(),)
        ).fetchone()[0]
