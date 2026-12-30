"""
Investments: what each of the character's pots is worth now
(engine/investments.py). Whether money is in one is a flag on the
character (invest_<id>).
"""

from .connection import connect, current_game


def get_investments():
    """The pots' values, as {pot id: value}."""

    with connect() as db:
        rows = db.execute(
            "SELECT pot, value FROM investments WHERE game_id = ?", (current_game(),)
        ).fetchall()

    return dict(rows)


def set_investment(pot, value):
    with connect() as db:
        db.execute(
            "INSERT OR REPLACE INTO investments (game_id, pot, value) VALUES (?, ?, ?)",
            (current_game(), pot, value),
        )


def drop_investment(pot):
    with connect() as db:
        db.execute("DELETE FROM investments WHERE game_id = ? AND pot = ?", (current_game(), pot))
