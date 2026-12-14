"""
Spreading disasters: how far each of the character's disasters has
spread (engine/disasters.py). Whether one is happening is a flag on the
character (disaster_<id>).
"""

from .connection import connect, current_game


def get_disasters():
    """The disasters' levels, as {disaster id: level}."""

    with connect() as db:
        rows = db.execute(
            "SELECT disaster, level FROM disasters WHERE game_id = ?", (current_game(),)
        ).fetchall()

    return dict(rows)


def set_disaster(disaster, level):
    with connect() as db:
        db.execute(
            "INSERT OR REPLACE INTO disasters (game_id, disaster, level) VALUES (?, ?, ?)",
            (current_game(), disaster, level),
        )


def drop_disaster(disaster):
    with connect() as db:
        db.execute(
            "DELETE FROM disasters WHERE game_id = ? AND disaster = ?", (current_game(), disaster)
        )
