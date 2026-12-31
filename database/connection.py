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
import itertools
import os
import sqlite3
import threading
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

# This thread's open connection, the database it is for, and how many
# connect() blocks are open on it right now.
_local = threading.local()

# Numbers each opened connection and each undone change, for state_key().
_changes_seen = itertools.count()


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
        _local.version = next(_changes_seen)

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

    except BaseException:
        # The changes may be undone, which total_changes doesn't show.
        _local.version = next(_changes_seen)
        raise

    finally:
        _local.depth -= 1
        db.row_factory = row_factory


def state_key():
    """
    A value that stays the same only while nothing saved can have changed:
    this game, the rows this connection has written, and (data_version)
    anything another connection has. For remembering what was read.
    """

    db = _open()
    return (
        current_game(),
        _local.version,
        db.total_changes,
        db.execute("PRAGMA data_version").fetchone()[0],
    )


def remembered(copy):
    """
    For a function that only reads: keep what it returned until something
    is saved, instead of asking the database again. copy makes the caller's
    own copy, so changing it can't change what the next caller gets.
    Lists given as arguments are fine.
    """

    def decorate(read):
        memory = {}
        saved_at = None

        @functools.wraps(read)
        def reader(*args, **kwargs):
            nonlocal saved_at
            now = state_key()

            if now != saved_at:
                memory.clear()
                saved_at = now

            key = (_hashable(args), _hashable(tuple(sorted(kwargs.items()))))

            if key not in memory:
                memory[key] = read(*args, **kwargs)

            return copy(memory[key])

        return reader

    return decorate


def _hashable(values):
    return tuple(_hashable(v) if isinstance(v, (list, tuple)) else v for v in values)


def as_it_is(value):
    """For remembered(): the value can't be changed, so no copy is needed."""

    return value


def copy_rows(rows):
    """For remembered(): a list of dicts."""

    return [row.copy() for row in rows]


def copy_named_rows(rows):
    """For remembered(): a dict of dicts."""

    return {name: row.copy() for name, row in rows.items()}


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
