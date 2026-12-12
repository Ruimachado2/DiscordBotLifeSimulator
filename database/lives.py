"""
Finished lives (the hall), achievements and the epitaph vote.
"""

import sqlite3

from .connection import connect
from .votes import remember_voter


def unlock(achievement, day):
    with connect() as db:
        db.execute(
            "INSERT OR IGNORE INTO unlocked (achievement, day) VALUES (?, ?)", (achievement, day)
        )


def get_unlocked():
    """Achievement ids unlocked in this life, in the order they came."""

    with connect() as db:
        return [
            row[0] for row in db.execute("SELECT achievement FROM unlocked ORDER BY day, rowid")
        ]


def set_epitaph(life, text):
    with connect() as db:
        db.execute("UPDATE lives SET epitaph = ? WHERE id = ?", (text, life))


def save_epitaph_vote(life, user_id, option, name=None):
    with connect() as db:
        db.execute(
            """
            INSERT INTO epitaph_votes (life, user_id, option) VALUES (?, ?, ?)
            ON CONFLICT(life, user_id) DO UPDATE SET option = excluded.option
        """,
            (life, user_id, option),
        )
        remember_voter(db, user_id, name)


def get_epitaph_votes(life):
    with connect() as db:
        return dict(
            db.execute(
                """
            SELECT option, COUNT(*) FROM epitaph_votes
            WHERE life = ? GROUP BY option
        """,
                (life,),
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
            (id, age, days, cause, score, achievements, heirloom,
             inheritance, ended, name, image, personality)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
            (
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
    """Past lives, best score first (order="score") or newest first."""

    column = "score DESC, id DESC" if order == "score" else "id DESC"

    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute(f"SELECT * FROM lives ORDER BY {column} LIMIT ?", (limit,)).fetchall()

    lives = [dict(row) for row in rows]

    for life in lives:
        life["achievements"] = [a for a in life["achievements"].split(",") if a]

    return lives
