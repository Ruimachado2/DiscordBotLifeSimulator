"""
Portraits (engine/data/portraits.py): the picture an admin gave each
character, kept for the whole game, and who has appeared in the
current life, for /gallery (cleared when a new life starts).
"""

from .connection import connect, current_game


def get_pictures():
    """{portrait: image} for every character that has a picture."""

    with connect() as db:
        rows = db.execute(
            "SELECT portrait, image FROM portrait_pictures WHERE game_id = ?",
            (current_game(),),
        ).fetchall()

    return dict(rows)


def set_picture(portrait, image):
    """Give a character a picture (a saved file's path or a link); None removes it."""

    with connect() as db:
        if image is None:
            db.execute(
                "DELETE FROM portrait_pictures WHERE game_id = ? AND portrait = ?",
                (current_game(), portrait),
            )
        else:
            db.execute(
                "INSERT OR REPLACE INTO portrait_pictures (game_id, portrait, image) "
                "VALUES (?, ?, ?)",
                (current_game(), portrait, image),
            )


def save_appearance(portrait, name, day):
    """Count one more appearance (the first one saves the day they were met)."""

    with connect() as db:
        db.execute(
            """
            INSERT INTO appearances (game_id, portrait, name, first_day, times)
            VALUES (?, ?, ?, ?, 1)
            ON CONFLICT (game_id, portrait, name) DO UPDATE SET times = times + 1
            """,
            (current_game(), portrait, name, day),
        )


def get_appearances():
    """Everyone who appeared in this life, first met first."""

    with connect() as db:
        rows = db.execute(
            "SELECT portrait, name, first_day, times FROM appearances WHERE game_id = ? "
            "ORDER BY first_day, rowid",
            (current_game(),),
        ).fetchall()

    return [
        {"portrait": portrait, "name": name, "first_day": first_day, "times": times}
        for portrait, name, first_day, times in rows
    ]
