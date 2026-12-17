"""
The players in the current life: their personal tokens, favour and
what they did with tokens (engine/tokens.py). A player's row is their
voter_stats row (votes.py), so it lasts one life, like the rest.
"""

import sqlite3

from .connection import connect, current_game
from .votes import remember_voter

PLAYER_DEFAULTS = {
    "interactions": 0,
    "tokens": 0,
    "favour": 0,
    "blessings": 0,
    "curses": 0,
    "backfired": 0,
}


def get_player(user_id):
    """A player's row in this life (all zeros for someone new), with their name."""

    with connect() as db:
        db.row_factory = sqlite3.Row
        row = db.execute(
            """
            SELECT voter_stats.*, voters.name
            FROM voter_stats LEFT JOIN voters USING (user_id)
            WHERE voter_stats.game_id = ? AND voter_stats.user_id = ?
            """,
            (current_game(), user_id),
        ).fetchone()

    if row is None:
        return {"user_id": user_id, "name": None, "days": 0, **PLAYER_DEFAULTS}

    player = dict(row)
    del player["game_id"]
    return player


def set_player(user_id, **values):
    """Set a player's columns (tokens, favour...), adding their row if needed."""

    game = current_game()

    with connect() as db:
        db.execute(
            "INSERT OR IGNORE INTO voter_stats (game_id, user_id) VALUES (?, ?)", (game, user_id)
        )

        for column, value in values.items():
            db.execute(
                f"UPDATE voter_stats SET {column} = ? WHERE game_id = ? AND user_id = ?",
                (value, game, user_id),
            )


def remember_player_name(user_id, name):
    """Keep a player's latest name (for things they do outside a vote)."""

    with connect() as db:
        remember_voter(db, user_id, name)


def add_token_action(day, user_id, action, target=None, until_day=None):
    """Record something a player spent a token on (until_day: for spells, the last day)."""

    with connect() as db:
        db.execute(
            """
            INSERT INTO token_actions (game_id, day, user_id, action, target, until_day)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (current_game(), day, user_id, action, target, until_day),
        )


def get_token_actions(action=None, day=None):
    """
    Token actions in this life, oldest first, as dicts with an id and
    the player's name. Filter by action and/or the day they were taken.
    """

    query = """
        SELECT token_actions.rowid AS id, token_actions.day, token_actions.user_id,
               token_actions.action, token_actions.target, token_actions.until_day,
               voters.name AS player_name
        FROM token_actions LEFT JOIN voters USING (user_id)
        WHERE token_actions.game_id = ?
    """
    params = [current_game()]

    if action is not None:
        query += " AND token_actions.action = ?"
        params.append(action)

    if day is not None:
        query += " AND token_actions.day = ?"
        params.append(day)

    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute(query + " ORDER BY token_actions.rowid", params).fetchall()

    return [dict(row) for row in rows]


def set_token_target(action_id, target):
    """Change what a token action was aimed at (or how it turned out)."""

    with connect() as db:
        db.execute(
            "UPDATE token_actions SET target = ? WHERE game_id = ? AND rowid = ?",
            (target, current_game(), action_id),
        )


def end_token_action(action_id):
    """End a lasting action now (a spell that wore off or broke)."""

    with connect() as db:
        db.execute(
            "UPDATE token_actions SET until_day = -1 WHERE game_id = ? AND rowid = ?",
            (current_game(), action_id),
        )
