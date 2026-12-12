"""
Opening the database. The bot uses data/life.db; the offline tester
points it somewhere else with use().
"""

import os
import sqlite3

os.makedirs("data", exist_ok=True)

DB_PATH = "data/life.db"

# True when DB_PATH is a "file:...?mode=memory" URI (used by the offline
# tester to simulate many lives quickly).
DB_IS_URI = False


def use(path, uri=False):
    """Use another database file (or an in-memory URI) from now on."""

    global DB_PATH, DB_IS_URI
    DB_PATH = str(path)
    DB_IS_URI = uri


def connect():
    return sqlite3.connect(DB_PATH, uri=DB_IS_URI)
