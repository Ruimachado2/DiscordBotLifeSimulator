"""
Votes on the daily poll, lucky-token presses, and each voter's credit.
Voters are saved by Discord user ID, with their latest username.
"""

import sqlite3

from .connection import connect, current_game


def remember_voter(db, user_id, name):
    if name:
        db.execute(
            """
            INSERT INTO voters (user_id, name) VALUES (?, ?)
            ON CONFLICT(user_id) DO UPDATE SET name = excluded.name
        """,
            (user_id, name),
        )


def save_vote(day, user_id, option, name=None):
    """
    Record a vote. Voters are kept by their Discord user id, which never
    changes; name (their username) is just refreshed for display.
    """

    with connect() as db:
        db.execute(
            """
            INSERT INTO votes (game_id, day, user_id, option)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(game_id, day, user_id)
            DO UPDATE SET option = excluded.option
        """,
            (current_game(), day, user_id, option),
        )
        remember_voter(db, user_id, name)


def move_vote(day, user_id, option):
    """Change a vote already cast (the possessed voter, engine/possession.py)."""

    with connect() as db:
        db.execute(
            "UPDATE votes SET option = ? WHERE game_id = ? AND day = ? AND user_id = ?",
            (option, current_game(), day, user_id),
        )


def remove_vote(day, user_id):
    """Throw a vote away (a muted voter, engine/hexes.py)."""

    with connect() as db:
        db.execute(
            "DELETE FROM votes WHERE game_id = ? AND day = ? AND user_id = ?",
            (current_game(), day, user_id),
        )


def get_user_votes(day):
    """{user_id: option_index} for a day's poll."""

    with connect() as db:
        return dict(
            db.execute(
                "SELECT user_id, option FROM votes WHERE game_id = ? AND day = ?",
                (current_game(), day),
            ).fetchall()
        )


def clear_votes(day):
    """Forget a day's poll (after a veto, a new poll starts that day)."""

    game = current_game()

    with connect() as db:
        db.execute("DELETE FROM votes WHERE game_id = ? AND day = ?", (game, day))
        db.execute("DELETE FROM lucky_votes WHERE game_id = ? AND day = ?", (game, day))


def toggle_lucky(day, user_id, name=None):
    """Press or un-press the lucky token button. Returns True if now on."""

    game = current_game()

    with connect() as db:
        remember_voter(db, user_id, name)
        removed = db.execute(
            "DELETE FROM lucky_votes WHERE game_id = ? AND day = ? AND user_id = ?",
            (game, day, user_id),
        ).rowcount

        if removed:
            return False

        db.execute(
            "INSERT INTO lucky_votes (game_id, day, user_id) VALUES (?, ?, ?)", (game, day, user_id)
        )
        return True


def get_lucky_votes(day):
    with connect() as db:
        return db.execute(
            "SELECT COUNT(*) FROM lucky_votes WHERE game_id = ? AND day = ?", (current_game(), day)
        ).fetchone()[0]


def add_voter_credit(credits):
    """Add {user_id: {stat: amount}} to the voters' stats for this life."""

    game = current_game()

    with connect() as db:
        for user_id, stats in credits.items():
            db.execute(
                "INSERT OR IGNORE INTO voter_stats (game_id, user_id) VALUES (?, ?)",
                (game, user_id),
            )

            for stat, amount in stats.items():
                db.execute(
                    f"UPDATE voter_stats SET {stat} = {stat} + ? WHERE game_id = ? AND user_id = ?",
                    (amount, game, user_id),
                )


def get_voter_stats():
    """Every voter's stats in this life, with their latest username."""

    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute(
            """
            SELECT voter_stats.*, voters.name
            FROM voter_stats LEFT JOIN voters USING (user_id)
            WHERE voter_stats.game_id = ?
        """,
            (current_game(),),
        ).fetchall()

    stats = [dict(row) for row in rows]

    for row in stats:
        del row["game_id"]

    return stats


def get_votes(day):
    with connect() as db:
        rows = db.execute(
            """
            SELECT option, COUNT(*)
            FROM votes
            WHERE game_id = ? AND day = ?
            GROUP BY option
        """,
            (current_game(), day),
        ).fetchall()

        return dict(rows)
