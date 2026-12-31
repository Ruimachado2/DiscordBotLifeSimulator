"""
Life experiences: things that happened to the character and stay true
for the life (learning to drive...), with the day each one happened.
The list is in engine/data/experiences.py.
"""

from .connection import connect, current_game, remembered


@remembered(dict)
def get_experiences():
    """The character's life experiences as {id: day it happened}."""

    with connect() as db:
        rows = db.execute(
            "SELECT experience, day FROM experiences WHERE game_id = ?", (current_game(),)
        ).fetchall()

    return dict(rows)


def add_experience(experience, day):
    """Record a life experience (it keeps the first day if it's already there)."""

    with connect() as db:
        db.execute(
            "INSERT OR IGNORE INTO experiences (game_id, experience, day) VALUES (?, ?, ?)",
            (current_game(), experience, day),
        )


def drop_experience(experience):
    with connect() as db:
        db.execute(
            "DELETE FROM experiences WHERE game_id = ? AND experience = ?",
            (current_game(), experience),
        )
