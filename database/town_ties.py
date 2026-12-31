"""
How the townsfolk stand with each other (engine/town_ties.py): one row
for each pair who are pals, feuding or courting.
"""

from .connection import connect, current_game, remembered


@remembered
def get_town_ties():
    """Every tie as (first, second, tie), oldest first."""

    with connect() as db:
        return db.execute(
            "SELECT first, second, tie FROM town_ties WHERE game_id = ? ORDER BY day, rowid",
            (current_game(),),
        ).fetchall()


def set_town_tie(first, second, tie, day):
    with connect() as db:
        db.execute(
            "INSERT OR REPLACE INTO town_ties (game_id, first, second, tie, day)"
            " VALUES (?, ?, ?, ?, ?)",
            (current_game(), first, second, tie, day),
        )


def drop_town_tie(first, second):
    with connect() as db:
        db.execute(
            "DELETE FROM town_ties WHERE game_id = ? AND first = ? AND second = ?",
            (current_game(), first, second),
        )
