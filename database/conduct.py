"""
How honest and how kind the character's choices have been (engine/conduct.py).
"""

from .connection import connect, current_game


def get_conduct():
    """{scale: score}, only for scales that have moved."""

    with connect() as db:
        return dict(
            db.execute(
                "SELECT scale, score FROM conduct WHERE game_id = ?", (current_game(),)
            ).fetchall()
        )


def set_conduct(scale, score):
    with connect() as db:
        db.execute(
            "INSERT OR REPLACE INTO conduct (game_id, scale, score) VALUES (?, ?, ?)",
            (current_game(), scale, score),
        )
