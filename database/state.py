"""
The game's state: the open poll, the pace, the shop and activity
votes, and resetting everything.
"""

import sqlite3

from .connection import connect, current_game


def get_game_state():
    with connect() as db:
        db.row_factory = sqlite3.Row
        row = db.execute("SELECT * FROM game_state WHERE game_id = ?", (current_game(),)).fetchone()

    if row is None:
        raise RuntimeError(f"Game {current_game()} has no state: call open_game() first")

    result = dict(row)
    del result["game_id"]
    return result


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
        "home_limit",
        "home_date",
        "home_uses",
        "home_visit",
        "home_items",
        "home_message",
        "home_ends_at",
    }

    game = current_game()

    with connect() as db:
        for key, value in kwargs.items():
            if key in allowed:
                db.execute(f"UPDATE game_state SET {key} = ? WHERE game_id = ?", (value, game))


def reset_game():
    """Start a brand new life in this game: default stats, no history or votes."""

    game = current_game()

    with connect() as db:
        db.execute("DELETE FROM history WHERE game_id = ?", (game,))
        db.execute("DELETE FROM votes WHERE game_id = ?", (game,))
        db.execute("DELETE FROM scheduled WHERE game_id = ?", (game,))
        db.execute("DELETE FROM unlocked WHERE game_id = ?", (game,))
        db.execute("DELETE FROM voter_stats WHERE game_id = ?", (game,))
        db.execute("DELETE FROM token_actions WHERE game_id = ?", (game,))
        db.execute("DELETE FROM lucky_votes WHERE game_id = ?", (game,))
        db.execute("DELETE FROM daily_stats WHERE game_id = ?", (game,))
        db.execute("DELETE FROM shop_votes WHERE game_id = ?", (game,))
        db.execute("DELETE FROM activity_votes WHERE game_id = ?", (game,))
        db.execute("DELETE FROM home_votes WHERE game_id = ?", (game,))
        db.execute("DELETE FROM savings WHERE game_id = ?", (game,))
        db.execute("DELETE FROM parents WHERE game_id = ?", (game,))
        db.execute("DELETE FROM reputation WHERE game_id = ?", (game,))
        db.execute("DELETE FROM cast_members WHERE game_id = ?", (game,))
        db.execute("DELETE FROM wishes WHERE game_id = ?", (game,))
        db.execute("DELETE FROM moodlets WHERE game_id = ?", (game,))
        db.execute("DELETE FROM experiences WHERE game_id = ?", (game,))
        db.execute("DELETE FROM demon WHERE game_id = ?", (game,))
        db.execute("DELETE FROM henchperson WHERE game_id = ?", (game,))
        db.execute("DELETE FROM thoughts WHERE game_id = ?", (game,))
        db.execute("DELETE FROM town_ties WHERE game_id = ?", (game,))
        db.execute("DELETE FROM disasters WHERE game_id = ?", (game,))
        db.execute("DELETE FROM investments WHERE game_id = ?", (game,))
        db.execute("DELETE FROM predictions WHERE game_id = ?", (game,))
        db.execute("DELETE FROM high_stakes WHERE game_id = ?", (game,))
        db.execute("DELETE FROM appearances WHERE game_id = ?", (game,))
        db.execute("DELETE FROM conduct WHERE game_id = ?", (game,))
        db.execute("DELETE FROM marks WHERE game_id = ?", (game,))
        db.execute("DELETE FROM close_shaves WHERE game_id = ?", (game,))
        db.execute("DELETE FROM ambition_steps WHERE game_id = ?", (game,))
        db.execute("DELETE FROM causes WHERE game_id = ?", (game,))
        db.execute("DELETE FROM links WHERE game_id = ?", (game,))
        db.execute("DELETE FROM frog_targets WHERE game_id = ?", (game,))
        db.execute("UPDATE game_state SET recap_day = 0 WHERE game_id = ?", (game,))

        db.execute(
            """
            UPDATE character
            SET age=16,
                day=1,
                happiness=50,
                health=100,
                fitness=50,
                intelligence=50,
                academics=50,
                job_performance=50,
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
                cast_names='{}',
                personality='{}',
                momentum=0,
                leanings='{}',
                partner_personality='{}',
                lovers=0,
                gloom=0,
                place='home',
                place_day=1
            WHERE game_id = ?
        """,
            (game,),
        )

        db.execute(
            """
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
            WHERE game_id = ?
        """,
            (game,),
        )


def open_game(game_id):
    """Make a game's rows if it has none yet (a new Discord server)."""

    with connect() as db:
        db.execute("INSERT OR IGNORE INTO character (game_id) VALUES (?)", (game_id,))
        db.execute("INSERT OR IGNORE INTO game_state (game_id) VALUES (?)", (game_id,))


def list_games():
    """Every game's id."""

    with connect() as db:
        return [row[0] for row in db.execute("SELECT game_id FROM game_state ORDER BY game_id")]
