import sqlite3
import os

os.makedirs("data", exist_ok=True)

DB_PATH = "data/life.db"

# Set to True when DB_PATH is a "file:...?mode=memory" URI (used by the
# offline tester to simulate many lives quickly).
DB_IS_URI = False

def connect():
    return sqlite3.connect(DB_PATH, uri=DB_IS_URI)

# Stats kept between 0 and 100. Money has no limit (and can go into debt).
BOUNDED_STATS = ("happiness", "health", "intelligence", "social", "stress")


def add_missing_columns(db, table, columns):
    existing = {row[1] for row in db.execute(f"PRAGMA table_info({table})")}

    for name, definition in columns.items():
        if name not in existing:
            db.execute(f"ALTER TABLE {table} ADD COLUMN {name} {definition}")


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
                stress INTEGER DEFAULT 20,
                income INTEGER DEFAULT 0,
                living TEXT DEFAULT 'parents',
                alive INTEGER DEFAULT 1,
                cause_of_death TEXT,
                flags TEXT DEFAULT '',
                year_day INTEGER DEFAULT 0,
                vote_streak INTEGER DEFAULT 0,
                life INTEGER DEFAULT 1,
                fate_seed INTEGER DEFAULT 0,
                partner TEXT DEFAULT 'single',
                children INTEGER DEFAULT 0,
                pets INTEGER DEFAULT 0,
                form TEXT DEFAULT 'human',
                form_day INTEGER DEFAULT 1,
                life_name TEXT,
                life_image TEXT,
                tokens INTEGER DEFAULT 0,
                names TEXT DEFAULT '{}'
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
                outcome TEXT,
                voters INTEGER,
                fate INTEGER DEFAULT 0,
                age INTEGER
            )
        """)

        # Older databases were created before these columns existed.
        add_missing_columns(db, "history", {
            "event_id": "TEXT",
            "voters": "INTEGER",
            "fate": "INTEGER DEFAULT 0",
            "age": "INTEGER",
        })
        add_missing_columns(db, "character", {
            "income": "INTEGER DEFAULT 0",
            "living": "TEXT DEFAULT 'parents'",
            "alive": "INTEGER DEFAULT 1",
            "cause_of_death": "TEXT",
            "flags": "TEXT DEFAULT ''",
            "year_day": "INTEGER DEFAULT 0",
            "vote_streak": "INTEGER DEFAULT 0",
            "life": "INTEGER DEFAULT 1",
            "fate_seed": "INTEGER DEFAULT 0",
            "partner": "TEXT DEFAULT 'single'",
            "children": "INTEGER DEFAULT 0",
            "pets": "INTEGER DEFAULT 0",
            "form": "TEXT DEFAULT 'human'",
            "form_day": "INTEGER DEFAULT 1",
            "life_name": "TEXT",
            "life_image": "TEXT",
            "tokens": "INTEGER DEFAULT 0",
            "names": "TEXT DEFAULT '{}'",
        })

        # Achievements unlocked in the current life.
        db.execute("""
            CREATE TABLE IF NOT EXISTS unlocked (
                achievement TEXT PRIMARY KEY,
                day INTEGER
            )
        """)

        # The hall of past lives: one row per life that ended.
        db.execute("""
            CREATE TABLE IF NOT EXISTS lives (
                id INTEGER PRIMARY KEY,
                age INTEGER,
                days INTEGER,
                cause TEXT,
                score INTEGER,
                achievements TEXT,
                heirloom TEXT,
                inheritance INTEGER,
                ended TEXT,
                name TEXT,
                image TEXT
            )
        """)
        add_missing_columns(db, "lives", {
            "name": "TEXT", "image": "TEXT", "epitaph": "TEXT"
        })

        # Follow-up events waiting to happen on (or after) a given day.
        db.execute("""
            CREATE TABLE IF NOT EXISTS scheduled (
                event_id TEXT,
                day INTEGER
            )
        """)

        db.execute("""
            CREATE TABLE IF NOT EXISTS votes (
                day INTEGER,
                user_id INTEGER,
                option INTEGER,
                PRIMARY KEY (day, user_id)
            )
        """)

        # Everyone who has voted, by their permanent Discord user id. The
        # name is their username, refreshed every time they vote.
        db.execute("""
            CREATE TABLE IF NOT EXISTS voters (
                user_id INTEGER PRIMARY KEY,
                name TEXT
            )
        """)

        # What each voter did in the current life, for the voter awards.
        db.execute("""
            CREATE TABLE IF NOT EXISTS voter_stats (
                user_id INTEGER PRIMARY KEY,
                days INTEGER DEFAULT 0,
                backed_winner INTEGER DEFAULT 0,
                deadly INTEGER DEFAULT 0,
                lucky INTEGER DEFAULT 0,
                jinxed INTEGER DEFAULT 0,
                fate INTEGER DEFAULT 0
            )
        """)

        # Who pressed the lucky token button in today's poll.
        db.execute("""
            CREATE TABLE IF NOT EXISTS lucky_votes (
                day INTEGER,
                user_id INTEGER,
                PRIMARY KEY (day, user_id)
            )
        """)

        # Votes on a finished life's epitaph.
        db.execute("""
            CREATE TABLE IF NOT EXISTS epitaph_votes (
                life INTEGER,
                user_id INTEGER,
                option INTEGER,
                PRIMARY KEY (life, user_id)
            )
        """)

        db.execute("""
            CREATE TABLE IF NOT EXISTS game_state (
                id INTEGER PRIMARY KEY,
                active INTEGER DEFAULT 0,
                current_event TEXT,
                channel_id INTEGER,
                message_id INTEGER,
                ends_at TEXT,
                omen TEXT,
                pace INTEGER DEFAULT 1,
                vetoed TEXT DEFAULT '',
                epitaph TEXT,
                epitaph_message INTEGER
            )
        """)
        add_missing_columns(db, "game_state", {
            "omen": "TEXT",
            "pace": "INTEGER DEFAULT 1",
            "vetoed": "TEXT DEFAULT ''",
            "epitaph": "TEXT",
            "epitaph_message": "INTEGER",
        })

        db.execute("""
            INSERT OR IGNORE INTO character (id) VALUES (1)
        """)

        db.execute("""
            INSERT OR IGNORE INTO game_state (id) VALUES (1)
        """)


def get_character():
    with connect() as db:
        db.row_factory = sqlite3.Row
        result = dict(db.execute(
            "SELECT * FROM character WHERE id = 1"
        ).fetchone())

    # Flags are stored as "a,b,c" and handed out as a sorted list.
    result["flags"] = sorted(f for f in (result["flags"] or "").split(",") if f)
    return result


def update_character(effects):
    with connect() as db:
        for stat, amount in effects.items():
            if stat in BOUNDED_STATS:
                db.execute(
                    f"""
                    UPDATE character
                    SET {stat} = MAX(0, MIN(100, {stat} + ?))
                    WHERE id = 1
                    """,
                    (amount,)
                )
            elif stat == "money":
                db.execute(
                    "UPDATE character SET money = money + ? WHERE id = 1",
                    (amount,)
                )


def advance_day(days_per_year):
    """
    Move to the next day. The character turns a year older once
    days_per_year days have passed at their current age (year_day
    counts them), so each life stage can age at its own speed.
    """

    with connect() as db:
        db.execute("""
            UPDATE character
            SET day = day + 1,
                age = age + (CASE WHEN year_day + 1 >= ? THEN 1 ELSE 0 END),
                year_day = (CASE WHEN year_day + 1 >= ? THEN 0
                            ELSE year_day + 1 END)
            WHERE id = 1
        """, (days_per_year, days_per_year))


def schedule_event(event_id, day):
    with connect() as db:
        db.execute(
            "INSERT INTO scheduled (event_id, day) VALUES (?, ?)",
            (event_id, day)
        )


def get_scheduled():
    """Every waiting follow-up as (event_id, day), soonest first."""

    with connect() as db:
        return db.execute(
            "SELECT event_id, day FROM scheduled ORDER BY day, rowid"
        ).fetchall()


def unschedule(event_id, up_to_day):
    """Remove an event's follow-ups that were due by up_to_day."""

    with connect() as db:
        db.execute(
            "DELETE FROM scheduled WHERE event_id = ? AND day <= ?",
            (event_id, up_to_day)
        )


def drop_expired(before_day):
    """Forget follow-ups that were due before before_day."""

    with connect() as db:
        db.execute("DELETE FROM scheduled WHERE day < ?", (before_day,))


def save_history(day, event_id, title, option, votes, dice, outcome,
                 voters=None, fate=False, age=None):
    with connect() as db:
        db.execute("""
            INSERT INTO history
            (day, event_id, event_title, chosen_option, votes, dice, outcome,
             voters, fate, age)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (day, event_id, title, option, votes, dice, outcome,
              voters, int(fate), age))


def get_life_history():
    """Every decision of the current life, oldest first."""

    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute("SELECT * FROM history ORDER BY id").fetchall()
        return [dict(row) for row in rows]


def unlock(achievement, day):
    with connect() as db:
        db.execute(
            "INSERT OR IGNORE INTO unlocked (achievement, day) VALUES (?, ?)",
            (achievement, day)
        )


def get_unlocked():
    """Achievement ids unlocked in this life, in the order they came."""

    with connect() as db:
        return [row[0] for row in db.execute(
            "SELECT achievement FROM unlocked ORDER BY day, rowid"
        )]


def set_epitaph(life, text):
    with connect() as db:
        db.execute("UPDATE lives SET epitaph = ? WHERE id = ?", (text, life))


def save_epitaph_vote(life, user_id, option, name=None):
    with connect() as db:
        db.execute("""
            INSERT INTO epitaph_votes (life, user_id, option) VALUES (?, ?, ?)
            ON CONFLICT(life, user_id) DO UPDATE SET option = excluded.option
        """, (life, user_id, option))
        _remember_voter(db, user_id, name)


def get_epitaph_votes(life):
    with connect() as db:
        return dict(db.execute("""
            SELECT option, COUNT(*) FROM epitaph_votes
            WHERE life = ? GROUP BY option
        """, (life,)).fetchall())


def record_life(life, age, days, cause, score, achievements, heirloom,
                inheritance, ended, name=None, image=None):
    with connect() as db:
        db.execute("""
            INSERT OR REPLACE INTO lives
            (id, age, days, cause, score, achievements, heirloom,
             inheritance, ended, name, image)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (life, age, days, cause, score, ",".join(achievements),
              heirloom, inheritance, ended, name, image))


def get_lives(order="score", limit=10):
    """Past lives, best score first (order="score") or newest first."""

    column = "score DESC, id DESC" if order == "score" else "id DESC"

    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute(
            f"SELECT * FROM lives ORDER BY {column} LIMIT ?", (limit,)
        ).fetchall()

    lives = [dict(row) for row in rows]

    for life in lives:
        life["achievements"] = [a for a in life["achievements"].split(",") if a]

    return lives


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


def _remember_voter(db, user_id, name):
    if name:
        db.execute("""
            INSERT INTO voters (user_id, name) VALUES (?, ?)
            ON CONFLICT(user_id) DO UPDATE SET name = excluded.name
        """, (user_id, name))


def save_vote(day, user_id, option, name=None):
    """
    Record a vote. Voters are kept by their Discord user id, which never
    changes; name (their username) is just refreshed for display.
    """

    with connect() as db:
        db.execute("""
            INSERT INTO votes (day, user_id, option)
            VALUES (?, ?, ?)
            ON CONFLICT(day, user_id)
            DO UPDATE SET option = excluded.option
        """, (day, user_id, option))
        _remember_voter(db, user_id, name)


def get_user_votes(day):
    """{user_id: option_index} for a day's poll."""

    with connect() as db:
        return dict(db.execute(
            "SELECT user_id, option FROM votes WHERE day = ?", (day,)
        ).fetchall())


def clear_votes(day):
    """Forget a day's poll (after a veto, a new poll starts that day)."""

    with connect() as db:
        db.execute("DELETE FROM votes WHERE day = ?", (day,))
        db.execute("DELETE FROM lucky_votes WHERE day = ?", (day,))


def toggle_lucky(day, user_id, name=None):
    """Press or un-press the lucky token button. Returns True if now on."""

    with connect() as db:
        _remember_voter(db, user_id, name)
        removed = db.execute(
            "DELETE FROM lucky_votes WHERE day = ? AND user_id = ?",
            (day, user_id)
        ).rowcount

        if removed:
            return False

        db.execute("INSERT INTO lucky_votes (day, user_id) VALUES (?, ?)",
                   (day, user_id))
        return True


def get_lucky_votes(day):
    with connect() as db:
        return db.execute(
            "SELECT COUNT(*) FROM lucky_votes WHERE day = ?", (day,)
        ).fetchone()[0]


def add_voter_credit(credits):
    """Add {user_id: {stat: amount}} to the voters' stats for this life."""

    with connect() as db:
        for user_id, stats in credits.items():
            db.execute("INSERT OR IGNORE INTO voter_stats (user_id) VALUES (?)",
                       (user_id,))

            for stat, amount in stats.items():
                db.execute(
                    f"UPDATE voter_stats SET {stat} = {stat} + ? "
                    "WHERE user_id = ?", (amount, user_id)
                )


def get_voter_stats():
    """Every voter's stats in this life, with their latest username."""

    with connect() as db:
        db.row_factory = sqlite3.Row
        rows = db.execute("""
            SELECT voter_stats.*, voters.name
            FROM voter_stats LEFT JOIN voters USING (user_id)
        """).fetchall()

    return [dict(row) for row in rows]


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
        "message_id", "ends_at", "omen", "pace", "vetoed",
        "epitaph", "epitaph_message"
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
        db.execute("DELETE FROM scheduled")
        db.execute("DELETE FROM unlocked")
        db.execute("DELETE FROM voter_stats")
        db.execute("DELETE FROM lucky_votes")

        db.execute("""
            UPDATE character
            SET age=16,
                day=1,
                happiness=50,
                health=100,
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
                names='{}'
            WHERE id=1
        """)

        db.execute("""
            UPDATE game_state
            SET active=0,
                current_event=NULL,
                message_id=NULL,
                ends_at=NULL,
                omen=NULL,
                vetoed=''
            WHERE id=1
        """)


def set_character(**values):
    """Set character fields directly (flags as a list of names)."""

    allowed = {
        "age", "day", "happiness", "health", "intelligence",
        "social", "money", "stress", "income", "living",
        "alive", "cause_of_death", "flags", "year_day",
        "vote_streak", "life", "fate_seed", "partner", "children", "pets", "form", "form_day",
        "life_name", "life_image", "tokens", "names"
    }

    if "flags" in values:
        values["flags"] = ",".join(sorted(set(values["flags"])))

    with connect() as db:
        for key, value in values.items():
            if key in allowed:
                db.execute(
                    f"UPDATE character SET {key} = ? WHERE id = 1",
                    (value,)
                )
