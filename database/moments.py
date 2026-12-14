"""
Channel moments (engine/moments.py): players' guesses for the open poll
(/predict) and which poll was the last high-stakes one.
"""

from .connection import connect, current_game


def save_prediction(day, user_id, guess):
    """A player's guess for today's roll (a new guess replaces the old)."""

    with connect() as db:
        db.execute(
            "INSERT OR REPLACE INTO predictions (game_id, day, user_id, guess) VALUES (?, ?, ?, ?)",
            (current_game(), day, user_id, guess),
        )


def get_predictions(day):
    """{user_id: guess} for a day's poll."""

    with connect() as db:
        return dict(
            db.execute(
                "SELECT user_id, guess FROM predictions WHERE game_id = ? AND day = ?",
                (current_game(), day),
            ).fetchall()
        )


def clear_predictions():
    with connect() as db:
        db.execute("DELETE FROM predictions WHERE game_id = ?", (current_game(),))


def get_high_stakes():
    """The last high-stakes poll as {"day", "date"} (an ISO date), or None."""

    with connect() as db:
        row = db.execute(
            "SELECT day, date FROM high_stakes WHERE game_id = ?", (current_game(),)
        ).fetchone()

    return {"day": row[0], "date": row[1]} if row else None


def set_high_stakes(day, date):
    with connect() as db:
        db.execute(
            "INSERT OR REPLACE INTO high_stakes (game_id, day, date) VALUES (?, ?, ?)",
            (current_game(), day, date),
        )
