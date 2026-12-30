"""
Votes in the menu votes players start themselves (/shop, /activity),
one table per kind ("shop_votes", "activity_votes"), kept by visit
number so an old vote's buttons can't vote in a new one.
"""

from .connection import connect, current_game
from .votes import remember_voter

# The kinds of menu (engine MENUS) and their vote tables.
MENU_VOTE_TABLES = {"shop": "shop_votes", "activity": "activity_votes", "home": "home_votes"}


def save_menu_vote(kind, visit, user_id, option, name=None):
    """Record (or change) someone's vote in a menu vote."""

    with connect() as db:
        db.execute(
            f"""
            INSERT INTO {MENU_VOTE_TABLES[kind]} (game_id, visit, user_id, option)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(game_id, visit, user_id)
            DO UPDATE SET option = excluded.option
        """,
            (current_game(), visit, user_id, option),
        )
        remember_voter(db, user_id, name)


def get_user_menu_votes(kind, visit):
    """{user_id: option_index} for a menu vote."""

    with connect() as db:
        return dict(
            db.execute(
                f"SELECT user_id, option FROM {MENU_VOTE_TABLES[kind]}"
                " WHERE game_id = ? AND visit = ?",
                (current_game(), visit),
            ).fetchall()
        )


def get_menu_votes(kind, visit):
    """{option_index: vote_count} for a menu vote."""

    with connect() as db:
        rows = db.execute(
            f"SELECT option, COUNT(*) FROM {MENU_VOTE_TABLES[kind]}"
            " WHERE game_id = ? AND visit = ? GROUP BY option",
            (current_game(), visit),
        ).fetchall()

        return dict(rows)
