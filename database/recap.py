"""
What the weekly recap reads: the stats day by day, and the moments,
achievements and voters since a given day of the current life.
"""

import sqlite3

from .connection import connect

STAT_COLUMNS = ("happiness", "health", "fitness", "intelligence", "social", "money", "stress")


def save_daily_stats(character, day):
    with connect() as db:
        db.execute(
            f"INSERT OR REPLACE INTO daily_stats (day, {', '.join(STAT_COLUMNS)})"
            f" VALUES (?, {', '.join('?' * len(STAT_COLUMNS))})",
            (day, *(character[stat] for stat in STAT_COLUMNS)),
        )


def get_daily_stats(after_day):
    """Each day's stats after after_day, oldest first."""

    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute(
            "SELECT * FROM daily_stats WHERE day > ? ORDER BY day", (after_day,)
        ).fetchall()
        return [dict(row) for row in rows]


def get_history_since(after_day):
    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute(
            "SELECT * FROM history WHERE day > ? ORDER BY id", (after_day,)
        ).fetchall()
        return [dict(row) for row in rows]


def get_unlocked_since(after_day):
    with connect() as db:
        return [
            row[0]
            for row in db.execute(
                "SELECT achievement FROM unlocked WHERE day > ? ORDER BY day", (after_day,)
            )
        ]


def get_voter_days_since(after_day):
    """[(name, days voted)] since after_day, most active first."""

    with connect() as db:
        return db.execute(
            """
            SELECT COALESCE(voters.name, votes.user_id), COUNT(*) AS days
            FROM votes LEFT JOIN voters ON voters.user_id = votes.user_id
            WHERE votes.day > ?
            GROUP BY votes.user_id
            ORDER BY days DESC, MIN(votes.day)
        """,
            (after_day,),
        ).fetchall()
