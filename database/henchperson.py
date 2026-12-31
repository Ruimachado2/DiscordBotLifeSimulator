"""
The henchperson: their name and loyalty (engine/henchperson.py). Whether
the character has one is a flag on the character (has_henchperson).
"""

from .connection import connect, current_game, remembered


def _copy_hench(person):
    return person.copy() if person else None


@remembered(_copy_hench)
def get_henchperson():
    """The henchperson as {"name", "loyalty"}, or None."""

    with connect() as db:
        row = db.execute(
            "SELECT name, loyalty FROM henchperson WHERE game_id = ?", (current_game(),)
        ).fetchone()

    return {"name": row[0], "loyalty": row[1]} if row else None


def set_henchperson(name, loyalty):
    with connect() as db:
        db.execute(
            "INSERT OR REPLACE INTO henchperson (game_id, name, loyalty) VALUES (?, ?, ?)",
            (current_game(), name, loyalty),
        )


def drop_henchperson():
    with connect() as db:
        db.execute("DELETE FROM henchperson WHERE game_id = ?", (current_game(),))
