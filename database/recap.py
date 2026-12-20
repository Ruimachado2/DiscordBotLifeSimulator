"""
What the weekly recap reads: the stats day by day, and the moments,
achievements and voters since a given day of the current life.
"""

import sqlite3

from .connection import connect, current_game
from .history import without_game

STAT_COLUMNS = (
    "happiness",
    "health",
    "fitness",
    "intelligence",
    "academics",
    "job_performance",
    "social",
    "money",
    "stress",
)


def save_daily_stats(character, day, unused_stats=()):
    """Save the day's stats; ones that don't apply (no job) are saved empty."""

    with connect() as db:
        db.execute(
            f"INSERT OR REPLACE INTO daily_stats (game_id, day, {', '.join(STAT_COLUMNS)})"
            f" VALUES (?, ?, {', '.join('?' * len(STAT_COLUMNS))})",
            (
                current_game(),
                day,
                *(None if stat in unused_stats else character[stat] for stat in STAT_COLUMNS),
            ),
        )


def get_daily_stats(after_day):
    """Each day's stats after after_day, oldest first."""

    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute(
            "SELECT * FROM daily_stats WHERE game_id = ? AND day > ? ORDER BY day",
            (current_game(), after_day),
        ).fetchall()
        return [without_game(row) for row in rows]


def get_history_since(after_day):
    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute(
            "SELECT * FROM history WHERE game_id = ? AND day > ? ORDER BY id",
            (current_game(), after_day),
        ).fetchall()
        return [without_game(row) for row in rows]


def get_unlocked_since(after_day):
    with connect() as db:
        return [
            row[0]
            for row in db.execute(
                "SELECT achievement FROM unlocked WHERE game_id = ? AND day > ? ORDER BY day",
                (current_game(), after_day),
            )
        ]


def get_voter_days_since(after_day):
    """[(name, days voted)] since after_day, most active first."""

    with connect() as db:
        return db.execute(
            """
            SELECT COALESCE(voters.name, votes.user_id), COUNT(*) AS days
            FROM votes LEFT JOIN voters ON voters.user_id = votes.user_id
            WHERE votes.game_id = ? AND votes.day > ?
            GROUP BY votes.user_id
            ORDER BY days DESC, MIN(votes.day)
        """,
            (current_game(), after_day),
        ).fetchall()
