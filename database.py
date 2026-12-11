import sqlite3
import os

os.makedirs("data", exist_ok=True)

DB_PATH = "data/life.db"

def connect():
    return sqlite3.connect(DB_PATH)

def initialize():
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS character (
                id INTEGER PRIMARY KEY,
                age INTEGER DEFAULT 16,
                day INTEGER DEFAULT 1,
                happiness INTEGER DEFAULT 50,
                health INTEGER DEFAULT 100,
                intelligence INTEGER DEFAULT 50,
                social INTEGER DEFAULT 50,
                money INTEGER DEFAULT 50,
                stress INTEGER DEFAULT 20
            )
        """)

        db.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                day INTEGER,
                event_id TEXT,
                event_title TEXT,
                chosen_option TEXT,
                votes INTEGER,
                dice INTEGER,
                outcome TEXT
            )
        """)

        # Older databases were created before event_id existed.
        columns = [
            row[1] for row in db.execute("PRAGMA table_info(history)")
        ]

        if "event_id" not in columns:
            db.execute("ALTER TABLE history ADD COLUMN event_id TEXT")

        db.execute("""
            CREATE TABLE IF NOT EXISTS votes (
                day INTEGER,
                user_id INTEGER,
                option INTEGER,
                PRIMARY KEY (day, user_id)
            )
        """)

        db.execute("""
            CREATE TABLE IF NOT EXISTS game_state (
                id INTEGER PRIMARY KEY,
                active INTEGER DEFAULT 0,
                current_event TEXT,
                channel_id INTEGER,
                message_id INTEGER,
                ends_at TEXT
            )
        """)

        db.execute("""
            INSERT OR IGNORE INTO character (id) VALUES (1)
        """)

        db.execute("""
            INSERT OR IGNORE INTO game_state (id) VALUES (1)
        """)


def get_character():
    with connect() as db:
        db.row_factory = sqlite3.Row
        result = db.execute(
            "SELECT * FROM character WHERE id = 1"
        ).fetchone()
        return dict(result)


def update_character(effects):
    with connect() as db:
        for stat, amount in effects.items():
            if stat in (
                "happiness", "health", "intelligence",
                "social", "money", "stress"
            ):
                db.execute(
                    f"""
                    UPDATE character
                    SET {stat} = MAX(0, MIN(100, {stat} + ?))
                    WHERE id = 1
                    """,
                    (amount,)
                )


def advance_day():
    with connect() as db:
        db.execute("""
            UPDATE character
            SET day = day + 1,
                age = 16 + ((day) / 30)
            WHERE id = 1
        """)


def save_history(day, event_id, title, option, votes, dice, outcome):
    with connect() as db:
        db.execute("""
            INSERT INTO history
            (day, event_id, event_title, chosen_option, votes, dice, outcome)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (day, event_id, title, option, votes, dice, outcome))


def get_past_events():
    """Every (event_id, event_title) that has happened so far."""

    with connect() as db:
        return db.execute("""
            SELECT DISTINCT event_id, event_title FROM history
        """).fetchall()


def get_history():
    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute("""
            SELECT * FROM history ORDER BY id DESC LIMIT 10
        """).fetchall()
        return [dict(row) for row in rows]


def save_vote(day, user_id, option):
    with connect() as db:
        db.execute("""
            INSERT INTO votes (day, user_id, option)
            VALUES (?, ?, ?)
            ON CONFLICT(day, user_id)
            DO UPDATE SET option = excluded.option
        """, (day, user_id, option))


def get_votes(day):
    with connect() as db:
        rows = db.execute("""
            SELECT option, COUNT(*)
            FROM votes
            WHERE day = ?
            GROUP BY option
        """, (day,)).fetchall()

        return dict(rows)


def get_game_state():
    with connect() as db:
        db.row_factory = sqlite3.Row
        result = db.execute(
            "SELECT * FROM game_state WHERE id = 1"
        ).fetchone()
        return dict(result)


def update_game_state(**kwargs):
    allowed = {
        "active", "current_event", "channel_id",
        "message_id", "ends_at"
    }

    with connect() as db:
        for key, value in kwargs.items():
            if key in allowed:
                db.execute(
                    f"UPDATE game_state SET {key} = ? WHERE id = 1",
                    (value,)
                )


def reset_game():
    """Start a brand new life: default stats, no history or votes."""

    with connect() as db:
        db.execute("DELETE FROM history")
        db.execute("DELETE FROM votes")

        db.execute("""
            UPDATE character
            SET age=16,
                day=1,
                happiness=50,
                health=100,
                intelligence=50,
                social=50,
                money=50,
                stress=20
            WHERE id=1
        """)

        db.execute("""
            UPDATE game_state
            SET active=0,
                current_event=NULL,
                message_id=NULL,
                ends_at=NULL
            WHERE id=1
        """)


def set_character(**values):
    """Set character fields directly (used by the offline tester)."""

    allowed = {
        "age", "day", "happiness", "health", "intelligence",
        "social", "money", "stress"
    }

    with connect() as db:
        for key, value in values.items():
            if key in allowed:
                db.execute(
                    f"UPDATE character SET {key} = ? WHERE id = 1",
                    (value,)
                )
