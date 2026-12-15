"""
Checks that games in one database can't see or change each other (the
bot keeps one game per Discord server). Run it with:

    python -m playtester.games_check

It plays and fills game 1, then plays, ends, restarts and resets game 2,
and fails if anything game 1 owns changed, or if a still-empty game 3
can see anything from the other two. A query that forgets its
"WHERE game_id = ?" shows up here. Pre-commit and GitHub Actions run it.
"""

import random
import sqlite3
import sys
from collections.abc import Mapping

import database
import engine

from . import session
from .autopilot import simulated_day

# Fixed numbers that both games use, so a missing game_id filter on a
# day, visit or life would mix their rows up.
DAY = 2
VISIT = 1
LIFE = 1
VOTERS = (101, 102, 103)


def game_tables(db: sqlite3.Connection) -> list[str]:
    """Every table that belongs to a game (all but the shared voters)."""

    names = [
        row[0]
        for row in db.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%'"
        )
    ]
    return [name for name in names if name != "voters"]


def rows_of(game_id: int) -> dict[str, list[tuple[object, ...]]]:
    """Everything game_id owns, table by table, in a fixed order."""

    with database.connect() as db:
        return {
            table: sorted(
                db.execute(f"SELECT * FROM {table} WHERE game_id = ?", (game_id,)).fetchall(),
                key=repr,
            )
            for table in game_tables(db)
        }


def seen_by(game_id: int) -> dict[str, object]:
    """What every reading function returns for game_id."""

    with database.game(game_id):
        return {
            "character": database.get_character(),
            "game_state": database.get_game_state(),
            "life_history": database.get_life_history(),
            "past_events": database.get_past_events(),
            "history": database.get_history(),
            "scheduled": database.get_scheduled(),
            "unlocked": database.get_unlocked(),
            "lives": database.get_lives(order="newest", limit=1000),
            "voter_stats": database.get_voter_stats(),
            "votes": database.get_votes(DAY),
            "user_votes": database.get_user_votes(DAY),
            "lucky_votes": database.get_lucky_votes(DAY),
            "shop_votes": database.get_menu_votes("shop", VISIT),
            "activity_votes": database.get_menu_votes("activity", VISIT),
            "epitaph_votes": database.get_epitaph_votes(LIFE),
            "daily_stats": database.get_daily_stats(0),
            "history_since": database.get_history_since(0),
            "unlocked_since": database.get_unlocked_since(0),
            "voter_days_since": database.get_voter_days_since(0),
            "player": database.get_player(VOTERS[0]),
            "token_actions": database.get_token_actions(),
        }


def fill(game_id: int, seed: int, days: int) -> None:
    """Play a game for a while and write to every table it has."""

    with database.game(game_id):
        random.seed(seed)
        engine.new_life(inherit=False)

        for _ in range(days):
            if simulated_day("careful")["died"]:
                break

        for user in VOTERS:
            database.save_vote(DAY, user, user % 3, f"voter{user}")
            database.toggle_lucky(DAY, user, f"voter{user}")
            database.save_menu_vote("shop", VISIT, user, 0, f"voter{user}")
            database.save_menu_vote("activity", VISIT, user, 1, f"voter{user}")
            database.save_epitaph_vote(LIFE, user, 2, f"voter{user}")

        database.add_voter_credit({user: {"days": 1} for user in VOTERS})
        engine.count_interactions(VOTERS)
        database.set_player(VOTERS[0], tokens=2, favour=game_id % 5)
        database.add_token_action(DAY, VOTERS[0], "curse", "curse_hiccups", DAY + 2)
        database.schedule_event("course_exam", DAY + 100)
        database.update_game_state(channel_id=game_id, pace=3)

        # End the life and record it, so the hall and inheritance are used.
        database.set_character(alive=0, cause_of_death="the games check")
        engine.record_life(database.get_character())
        database.set_epitaph(database.get_character()["life"], "Checked.")


def differences(before: Mapping[str, object], after: Mapping[str, object]) -> list[str]:
    """The names whose value changed between two snapshots."""

    return [name for name in before if before[name] != after[name]]


def main() -> int:
    # The memory database lives as long as the shared connection is open.
    database.use("file:games_check?mode=memory&cache=shared", uri=True)
    database.initialize()
    session.VOTERS = len(VOTERS)

    for game_id in (1, 2, 3):
        database.open_game(game_id)

    empty = seen_by(3)
    problems: list[str] = []

    fill(1, seed=1, days=40)
    rows_before, seen_before = rows_of(1), seen_by(1)

    fill(2, seed=2, days=40)

    with database.game(2):
        engine.new_life()  # inherits from game 2's own last life
        database.reset_game()

    for name in differences(rows_before, rows_of(1)):
        problems.append(f"game 2 changed game 1's {name} table")

    for name in differences(seen_before, seen_by(1)):
        problems.append(f"game 1's {name} changed while game 2 played")

    for name in differences(empty, seen_by(3)):
        problems.append(f"empty game 3 sees rows in {name}")

    with database.connect() as db:
        for table in game_tables(db):
            columns = {row[1] for row in db.execute(f"PRAGMA table_info({table})")}

            if "game_id" not in columns:
                problems.append(f"table {table} has no game_id column")

    database.close()

    if problems:
        print("Games are not kept apart:")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    print("Games are kept apart.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
