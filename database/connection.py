"""
Opening the database, and choosing which game the queries are for.

One database holds many games (the bot keeps one per Discord server).
Every query is for the current game, chosen with game(); a query made
before one is chosen fails loudly instead of touching another game. The
choice belongs to the running asyncio task, so two servers handled at
the same time can't switch it under each other.

The bot uses data/life.db; the offline tester points it somewhere else
with use().
"""

import os
import sqlite3
from contextlib import contextmanager
from contextvars import ContextVar

os.makedirs("data", exist_ok=True)

DB_PATH = "data/life.db"

# True when DB_PATH is a "file:...?mode=memory" URI (used by the offline
# tester to simulate many lives quickly).
DB_IS_URI = False

_current_game: ContextVar[int] = ContextVar("current_game")


def use(path, uri=False):
    """Use another database file (or an in-memory URI) from now on."""

    global DB_PATH, DB_IS_URI
    DB_PATH = str(path)
    DB_IS_URI = uri


def connect():
    return sqlite3.connect(DB_PATH, uri=DB_IS_URI)


def current_game():
    """The id of the game queries are for. Fails if none was chosen."""

    try:
        return _current_game.get()
    except LookupError:
        raise RuntimeError("No game chosen: wrap the code in database.game(game_id)") from None


def select_game(game_id):
    """Choose the game for the rest of this task (the playtester uses it once)."""

    _current_game.set(int(game_id))


@contextmanager
def game(game_id):
    """Run the code inside for one game, then go back to the one before."""

    token = _current_game.set(int(game_id))
    try:
        yield
    finally:
        _current_game.reset(token)
