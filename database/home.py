"""The savings goal from the shop, and how long the parents have had company."""

from .connection import connect, current_game


def get_savings_goal():
    """(choice_key, label, price) of what's being saved for, or None."""

    with connect() as db:
        return db.execute(
            "SELECT choice_key, label, price FROM savings WHERE game_id = ?", (current_game(),)
        ).fetchone()


def set_savings_goal(choice_key, label, price):
    with connect() as db:
        db.execute(
            "INSERT OR REPLACE INTO savings VALUES (?, ?, ?, ?)",
            (current_game(), choice_key, label, price),
        )


def clear_savings_goal():
    with connect() as db:
        db.execute("DELETE FROM savings WHERE game_id = ?", (current_game(),))


def get_parent_days():
    """How long (in days) a grown-up character has been living with their parents."""

    with connect() as db:
        row = db.execute("SELECT days FROM parents WHERE game_id = ?", (current_game(),)).fetchone()
        return row[0] if row else 0


def set_parent_days(days):
    with connect() as db:
        db.execute("INSERT OR REPLACE INTO parents VALUES (?, ?)", (current_game(), days))
