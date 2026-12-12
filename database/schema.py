"""
The tables, created (or given their new columns) when the bot starts.
"""

from .connection import connect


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
                names TEXT DEFAULT '{}',
                personality TEXT DEFAULT '{}',
                momentum INTEGER DEFAULT 0,
                leanings TEXT DEFAULT '{}',
                partner_personality TEXT DEFAULT '{}'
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
        add_missing_columns(
            db,
            "history",
            {
                "event_id": "TEXT",
                "voters": "INTEGER",
                "fate": "INTEGER DEFAULT 0",
                "age": "INTEGER",
            },
        )
        add_missing_columns(
            db,
            "character",
            {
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
                "personality": "TEXT DEFAULT '{}'",
                "momentum": "INTEGER DEFAULT 0",
                "leanings": "TEXT DEFAULT '{}'",
                "partner_personality": "TEXT DEFAULT '{}'",
                "fitness": "INTEGER DEFAULT 50",
            },
        )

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
        add_missing_columns(
            db,
            "lives",
            {
                "name": "TEXT",
                "image": "TEXT",
                "epitaph": "TEXT",
                "personality": "TEXT",
            },
        )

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
                pace INTEGER DEFAULT 2,
                vetoed TEXT DEFAULT '',
                epitaph TEXT,
                epitaph_message INTEGER
            )
        """)
        add_missing_columns(
            db,
            "game_state",
            {
                "recap_day": "INTEGER DEFAULT 0",
                "omen": "TEXT",
                "pace": "INTEGER DEFAULT 2",
                "vetoed": "TEXT DEFAULT ''",
                "epitaph": "TEXT",
                "epitaph_message": "INTEGER",
                # The shop (/shop): visits allowed a day, today's visits,
                # and the open shop poll (its items, message and end).
                "shop_limit": "INTEGER DEFAULT 1",
                "shop_date": "TEXT",
                "shop_uses": "INTEGER DEFAULT 0",
                "shop_visit": "INTEGER DEFAULT 0",
                "shop_items": "TEXT",
                "shop_message": "INTEGER",
                "shop_ends_at": "TEXT",
                # The same for activities (/activity, /activitylimit).
                "activity_limit": "INTEGER DEFAULT 1",
                "activity_date": "TEXT",
                "activity_uses": "INTEGER DEFAULT 0",
                "activity_visit": "INTEGER DEFAULT 0",
                "activity_items": "TEXT",
                "activity_message": "INTEGER",
                "activity_ends_at": "TEXT",
            },
        )

        # Votes in the shop and activity votes, by visit number
        # (game_state.shop_visit, activity_visit).
        for table in ("shop_votes", "activity_votes"):
            db.execute(f"""
                CREATE TABLE IF NOT EXISTS {table} (
                    visit INTEGER,
                    user_id INTEGER,
                    option INTEGER,
                    PRIMARY KEY (visit, user_id)
                )
            """)

        # The character's stats at the end of each day of the current
        # life, for the weekly recap.
        db.execute("""
            CREATE TABLE IF NOT EXISTS daily_stats (
                day INTEGER PRIMARY KEY,
                happiness INTEGER,
                health INTEGER,
                intelligence INTEGER,
                social INTEGER,
                money INTEGER,
                stress INTEGER
            )
        """)
        add_missing_columns(db, "daily_stats", {"fitness": "INTEGER"})

        db.execute("""
            INSERT OR IGNORE INTO character (id) VALUES (1)
        """)

        db.execute("""
            INSERT OR IGNORE INTO game_state (id) VALUES (1)
        """)
