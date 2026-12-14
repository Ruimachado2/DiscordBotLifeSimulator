"""
Finished lives (the hall), achievements and the epitaph vote.
"""

import sqlite3

from .connection import connect, current_game
from .votes import remember_voter


def unlock(achievement, day):
    with connect() as db:
        db.execute(
            "INSERT OR IGNORE INTO unlocked (game_id, achievement, day) VALUES (?, ?, ?)",
            (current_game(), achievement, day),
        )


def get_unlocked():
    """Achievement ids unlocked in this life, in the order they came."""

    with connect() as db:
        return [
            row[0]
            for row in db.execute(
                "SELECT achievement FROM unlocked WHERE game_id = ? ORDER BY day, rowid",
                (current_game(),),
            )
        ]


def set_epitaph(life, text):
    with connect() as db:
        db.execute(
            "UPDATE lives SET epitaph = ? WHERE game_id = ? AND id = ?",
            (text, current_game(), life),
        )


def save_epitaph_vote(life, user_id, option, name=None):
    with connect() as db:
        db.execute(
            """
            INSERT INTO epitaph_votes (game_id, life, user_id, option) VALUES (?, ?, ?, ?)
            ON CONFLICT(game_id, life, user_id) DO UPDATE SET option = excluded.option
        """,
            (current_game(), life, user_id, option),
        )
        remember_voter(db, user_id, name)


def get_epitaph_votes(life):
    with connect() as db:
        return dict(
            db.execute(
                """
            SELECT option, COUNT(*) FROM epitaph_votes
            WHERE game_id = ? AND life = ? GROUP BY option
        """,
                (current_game(), life),
            ).fetchall()
        )


def record_life(
    life,
    age,
    days,
    cause,
    score,
    achievements,
    heirloom,
    inheritance,
    ended,
    name=None,
    image=None,
    personality=None,
):
    with connect() as db:
        db.execute(
            """
            INSERT OR REPLACE INTO lives
            (game_id, id, age, days, cause, score, achievements, heirloom,
             inheritance, ended, name, image, personality)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
            (
                current_game(),
                life,
                age,
                days,
                cause,
                score,
                ",".join(achievements),
                heirloom,
                inheritance,
                ended,
                name,
                image,
                personality,
            ),
        )


def get_lives(order="score", limit=10):
    """This game's past lives, best score first (order="score") or newest first."""

    column = "score DESC, id DESC" if order == "score" else "id DESC"

    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute(
            f"SELECT * FROM lives WHERE game_id = ? ORDER BY {column} LIMIT ?",
            (current_game(), limit),
        ).fetchall()

    lives = [dict(row) for row in rows]

    for life in lives:
        del life["game_id"]
        life["achievements"] = [a for a in life["achievements"].split(",") if a]

    return lives


def death_causes():
    """
    Every way this game's lives have ended, as (cause, times, first
    life), in the order they were first found.
    """

    with connect() as db:
        return db.execute(
            """
            SELECT cause, COUNT(*), MIN(id) FROM lives
            WHERE game_id = ? AND cause IS NOT NULL
            GROUP BY cause ORDER BY MIN(id)
            """,
            (current_game(),),
        ).fetchall()
