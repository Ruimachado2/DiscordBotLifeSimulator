"""
Votes in the shop poll (/shop), kept by visit number so an old shop
poll's buttons can't vote in a new one.
"""

from .connection import connect
from .votes import remember_voter


def save_shop_vote(visit, user_id, option, name=None):
    """Record (or change) someone's vote in a shop poll."""

    with connect() as db:
        db.execute(
            """
            INSERT INTO shop_votes (visit, user_id, option)
            VALUES (?, ?, ?)
            ON CONFLICT(visit, user_id)
            DO UPDATE SET option = excluded.option
        """,
            (visit, user_id, option),
        )
        remember_voter(db, user_id, name)


def get_shop_votes(visit):
    """{option_index: vote_count} for a shop poll."""

    with connect() as db:
        rows = db.execute(
            "SELECT option, COUNT(*) FROM shop_votes WHERE visit = ? GROUP BY option",
            (visit,),
        ).fetchall()

        return dict(rows)
