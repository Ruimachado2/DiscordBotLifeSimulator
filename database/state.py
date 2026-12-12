"""
The game's state: the open poll, the pace, the shop and activity
votes, and resetting everything.
"""

import sqlite3

from .connection import connect


def get_game_state():
    with connect() as db:
        db.row_factory = sqlite3.Row
        result = db.execute("SELECT * FROM game_state WHERE id = 1").fetchone()
        return dict(result)


def update_game_state(**kwargs):
    allowed = {
        "active",
        "current_event",
        "channel_id",
        "message_id",
        "ends_at",
        "omen",
        "pace",
        "vetoed",
        "epitaph",
        "epitaph_message",
        "recap_day",
        "shop_limit",
        "shop_date",
        "shop_uses",
        "shop_visit",
        "shop_items",
        "shop_message",
        "shop_ends_at",
        "activity_limit",
        "activity_date",
        "activity_uses",
        "activity_visit",
        "activity_items",
        "activity_message",
        "activity_ends_at",
    }

    with connect() as db:
        for key, value in kwargs.items():
            if key in allowed:
                db.execute(f"UPDATE game_state SET {key} = ? WHERE id = 1", (value,))


def reset_game():
    """Start a brand new life: default stats, no history or votes."""

    with connect() as db:
        db.execute("DELETE FROM history")
        db.execute("DELETE FROM votes")
        db.execute("DELETE FROM scheduled")
        db.execute("DELETE FROM unlocked")
        db.execute("DELETE FROM voter_stats")
        db.execute("DELETE FROM lucky_votes")
        db.execute("DELETE FROM daily_stats")
        db.execute("DELETE FROM shop_votes")
        db.execute("DELETE FROM activity_votes")
        db.execute("UPDATE game_state SET recap_day = 0 WHERE id = 1")

        db.execute("""
            UPDATE character
            SET age=16,
                day=1,
                happiness=50,
                health=100,
                fitness=50,
                intelligence=50,
                social=50,
                money=50,
                stress=20,
                income=0,
                living='parents',
                alive=1,
                cause_of_death=NULL,
                flags='',
                year_day=0,
                vote_streak=0,
                partner='single',
                children=0,
                pets=0,
                form='human',
                form_day=1,
                life_name=NULL,
                life_image=NULL,
                tokens=0,
                names='{}',
                personality='{}',
                momentum=0,
                leanings='{}',
                partner_personality='{}'
            WHERE id=1
        """)

        db.execute("""
            UPDATE game_state
            SET active=0,
                current_event=NULL,
                message_id=NULL,
                ends_at=NULL,
                omen=NULL,
                vetoed='',
                shop_items=NULL,
                shop_message=NULL,
                shop_ends_at=NULL,
                activity_items=NULL,
                activity_message=NULL,
                activity_ends_at=NULL
            WHERE id=1
        """)
