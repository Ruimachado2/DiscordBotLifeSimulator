"""
Opening the database, and choosing which game the queries are for.

One database holds many games (the bot keeps one per Discord server).
Every query is for the current game, chosen with game(); a query made
before one is chosen fails loudly instead of touching another game. The
choice belongs to the running asyncio task, so two servers handled at
the same time can't switch it under each other.

The bot uses data/life.db; the offline tester points it somewhere else
with use().

Each thread keeps one connection open and every query reuses it, rather
than opening a new one per call: opening one costs far more than most
queries (it reads the schema and starts with no prepared statements). The
bot runs everything on one asyncio thread and no query waits on Discord
in the middle, so sharing it is safe. `with connect() as db:` still saves
the block's changes when it ends, or undoes them all on an error.
"""

import functools
import os
import sqlite3
import threading
from collections.abc import Iterator
from contextlib import contextmanager
from contextvars import ContextVar

os.makedirs("data", exist_ok=True)

DB_PATH = "data/life.db"

# True when DB_PATH is a "file:...?mode=memory" URI (used by the offline
# tester to simulate many lives quickly).
DB_IS_URI = False

# How many different queries each connection keeps ready to run again.
# Some are built per stat or field (UPDATE character SET {stat}...), so
# the default of 128 is a little tight.
CACHED_STATEMENTS = 256

_current_game: ContextVar[int] = ContextVar("current_game")

# Answers already read inside a remembering() block, or None outside one.
_remembered: ContextVar[dict | None] = ContextVar("remembered", default=None)

# This thread's open connection, the database it is for, and how many
# connect() blocks are open on it right now.
_local = threading.local()


def use(path, uri=False):
    """Use another database file (or an in-memory URI) from now on."""

    global DB_PATH, DB_IS_URI
    close()
    DB_PATH = str(path)
    DB_IS_URI = uri


def close():
    """Close this thread's connection (the next query opens a new one)."""

    db = getattr(_local, "db", None)
    if db is not None:
        db.close()
    _local.db = None
    _local.depth = 0


def _open():
    """This thread's connection to the current database, opened if needed."""

    where = (DB_PATH, DB_IS_URI)

    if getattr(_local, "db", None) is None or _local.where != where:
        close()
        _local.db = sqlite3.connect(DB_PATH, uri=DB_IS_URI, cached_statements=CACHED_STATEMENTS)
        _local.where = where

    return _local.db


@contextmanager
def connect():
    """
    The shared connection, for one `with` block. When the outermost block
    ends its changes are saved, or all undone if it ended with an error,
    as with a fresh sqlite3 connection. A block opened inside another
    leaves that to the outer one, so it can't save half of its work.
    """

    db = _open()
    row_factory = db.row_factory
    db.row_factory = None  # a block before may have asked for sqlite3.Row
    outermost = _local.depth == 0
    _local.depth += 1

    try:
        if outermost:
            with db:
                yield db
        else:
            yield db

    finally:
        _local.depth -= 1
        db.row_factory = row_factory


@contextmanager
def remembering() -> Iterator[None]:
    """
    Read each @remembered answer only once inside this block, however
    often it's asked. For checking thousands of cards against the same
    character: nothing may be saved inside the block, or a later read
    would miss it.
    """

    token = _remembered.set({})
    try:
        yield
    finally:
        _remembered.reset(token)


def remembered(read):
    """
    Mark a query whose answer a remembering() block may keep. Callers
    get the same object each time there, so they mustn't change it.
    """

    @functools.wraps(read)
    def reader(*args, **kwargs):
        answers = _remembered.get()

        if answers is None:
            return read(*args, **kwargs)

        key = (read, current_game(), _fixed(args), _fixed(tuple(kwargs.items())))

        if key not in answers:
            answers[key] = read(*args, **kwargs)

        return answers[key]

    return reader


def _fixed(value):
    """Lists inside arguments as tuples, so they can be part of a key."""

    if isinstance(value, (list, tuple)):
        return tuple(_fixed(item) for item in value)

    return value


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
