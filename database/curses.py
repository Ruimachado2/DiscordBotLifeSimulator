"""Curses voters put on the character (engine/curses.py), for the current life."""

from .connection import connect, current_game


def add_curse(curse, user_id, until_day):
    """Record a curse cast by a voter, lasting to the end of until_day."""

    with connect() as db:
        db.execute(
            "INSERT INTO curses (game_id, curse, user_id, until_day) VALUES (?, ?, ?, ?)",
            (current_game(), curse, user_id, until_day),
        )


def get_curses():
    """Every curse cast this life, as dicts: curse, user_id, until_day, name."""

    with connect() as db:
        rows = db.execute(
            """
            SELECT curses.curse, curses.user_id, curses.until_day, voters.name
            FROM curses LEFT JOIN voters ON voters.user_id = curses.user_id
            WHERE curses.game_id = ? ORDER BY curses.rowid
            """,
            (current_game(),),
        ).fetchall()

    return [
        {"curse": curse, "user_id": user, "until_day": until, "name": name}
        for curse, user, until, name in rows
    ]


def end_curse(curse):
    """End a curse now (it stays on record as cast)."""

    with connect() as db:
        db.execute(
            "UPDATE curses SET until_day = -1 WHERE game_id = ? AND curse = ? AND until_day >= 0",
            (current_game(), curse),
        )
