"""
The tables, created when the bot starts. Every table but voters belongs
to one game (its game_id column); a game's character and game_state
rows are made by open_game() (state.py).
"""

from . import connection
from .connection import connect

# Raise this when the tables change. A file one step behind is brought
# up to date by UPGRADES; anything older is refused instead of half
# working.
SCHEMA_VERSION = 12


# How to bring a file from each old version to the next one.
UPGRADES = {
    # 11 -> 12: the /home menu (homes), beside the shop and activities.
    11: [
        "ALTER TABLE game_state ADD COLUMN home_limit INTEGER DEFAULT 1",
        "ALTER TABLE game_state ADD COLUMN home_date TEXT",
        "ALTER TABLE game_state ADD COLUMN home_uses INTEGER DEFAULT 0",
        "ALTER TABLE game_state ADD COLUMN home_visit INTEGER DEFAULT 0",
        "ALTER TABLE game_state ADD COLUMN home_items TEXT",
        "ALTER TABLE game_state ADD COLUMN home_message INTEGER",
        "ALTER TABLE game_state ADD COLUMN home_ends_at TEXT",
    ],
    # 2 -> 3: extra partners (lovers) beside the main one.
    2: ["ALTER TABLE character ADD COLUMN lovers INTEGER DEFAULT 0"],
    # 3 -> 4: gloom, building up towards depression.
    3: ["ALTER TABLE character ADD COLUMN gloom INTEGER DEFAULT 0"],
    # 4 -> 5: personal tokens and favour (engine/tokens.py).
    4: [
        "ALTER TABLE voter_stats ADD COLUMN interactions INTEGER DEFAULT 0",
        "ALTER TABLE voter_stats ADD COLUMN tokens INTEGER DEFAULT 0",
        "ALTER TABLE voter_stats ADD COLUMN favour INTEGER DEFAULT 0",
        "ALTER TABLE voter_stats ADD COLUMN blessings INTEGER DEFAULT 0",
        "ALTER TABLE voter_stats ADD COLUMN curses INTEGER DEFAULT 0",
        "ALTER TABLE voter_stats ADD COLUMN backfired INTEGER DEFAULT 0",
    ],
    # 5 -> 6: places away from home (engine/places.py).
    5: [
        "ALTER TABLE character ADD COLUMN place TEXT DEFAULT 'home'",
        "ALTER TABLE character ADD COLUMN place_day INTEGER DEFAULT 1",
    ],
    # 6 -> 7: the Ankh became the Phoenix Amulet (engine/phoenix_amulet.py):
    # owners keep it, and its cards keep their history and follow-ups.
    6: [
        *(
            f"UPDATE character SET flags = REPLACE(flags, '{old}', '{new}')"
            for old, new in (
                ("item_ankh", "item_phoenix_amulet"),
                ("ankh_glow", "phoenix_glow"),
                ("ankh_whispers", "phoenix_whispers"),
            )
        ),
        *(
            f"UPDATE {table} SET event_id = 'phoenix_' || SUBSTR(event_id, 6) WHERE event_id LIKE 'ankh^_%' ESCAPE '^'"
            for table in ("history", "scheduled")
        ),
    ],
    # 7 -> 8: the history remembers which option was picked by its key,
    # so later cards can ask what happened (engine/past.py).
    7: ["ALTER TABLE history ADD COLUMN option_key TEXT"],
    # 8 -> 9: the character's `names` column became `cast_names`.
    8: ["ALTER TABLE character RENAME COLUMN names TO cast_names"],
    # 9 -> 10: the academics and job performance stats.
    9: [
        "ALTER TABLE character ADD COLUMN academics INTEGER DEFAULT 50",
        "ALTER TABLE character ADD COLUMN job_performance INTEGER DEFAULT 50",
        "ALTER TABLE daily_stats ADD COLUMN academics INTEGER",
        "ALTER TABLE daily_stats ADD COLUMN job_performance INTEGER",
    ],
    # 10 -> 11: a job is its own flag, no longer just having an income.
    10: [
        "UPDATE character SET flags = "
        "CASE WHEN flags = '' THEN 'has_job' ELSE flags || ',has_job' END "
        "WHERE income > 0"
    ],
}


def initialize():
    with connect() as db:
        version = db.execute("PRAGMA user_version").fetchone()[0]
        has_tables = db.execute(
            "SELECT COUNT(*) FROM sqlite_master WHERE type = 'table'"
        ).fetchone()[0]

        while has_tables and version in UPGRADES:
            for statement in UPGRADES[version]:
                db.execute(statement)
            version += 1
            db.execute(f"PRAGMA user_version = {version}")

        if has_tables and version != SCHEMA_VERSION:
            raise RuntimeError(
                f"{connection.DB_PATH} was made by an older version of the game "
                f"(schema {version}, now {SCHEMA_VERSION}). Delete it to start afresh."
            )

        db.execute("""
            CREATE TABLE IF NOT EXISTS character (
                game_id INTEGER PRIMARY KEY,
                age INTEGER DEFAULT 16,
                day INTEGER DEFAULT 1,
                happiness INTEGER DEFAULT 50,
                health INTEGER DEFAULT 100,
                fitness INTEGER DEFAULT 50,
                intelligence INTEGER DEFAULT 50,
                academics INTEGER DEFAULT 50,
                job_performance INTEGER DEFAULT 50,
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
                cast_names TEXT DEFAULT '{}',
                personality TEXT DEFAULT '{}',
                momentum INTEGER DEFAULT 0,
                leanings TEXT DEFAULT '{}',
                partner_personality TEXT DEFAULT '{}',
                lovers INTEGER DEFAULT 0,
                gloom INTEGER DEFAULT 0,
                place TEXT DEFAULT 'home',
                place_day INTEGER DEFAULT 1
            )
        """)

        db.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                game_id INTEGER NOT NULL,
                day INTEGER,
                event_id TEXT,
                event_title TEXT,
                chosen_option TEXT,
                votes INTEGER,
                dice INTEGER,
                outcome TEXT,
                voters INTEGER,
                fate INTEGER DEFAULT 0,
                age INTEGER,
                option_key TEXT
            )
        """)
        db.execute("CREATE INDEX IF NOT EXISTS history_game ON history (game_id, day)")

        # Achievements unlocked in the current life.
        db.execute("""
            CREATE TABLE IF NOT EXISTS unlocked (
                game_id INTEGER,
                achievement TEXT,
                day INTEGER,
                PRIMARY KEY (game_id, achievement)
            )
        """)

        # The hall of past lives: one row per life that ended. id is the
        # life's number in its game.
        db.execute("""
            CREATE TABLE IF NOT EXISTS lives (
                game_id INTEGER,
                id INTEGER,
                age INTEGER,
                days INTEGER,
                cause TEXT,
                score INTEGER,
                achievements TEXT,
                heirloom TEXT,
                inheritance INTEGER,
                ended TEXT,
                name TEXT,
                image TEXT,
                epitaph TEXT,
                personality TEXT,
                PRIMARY KEY (game_id, id)
            )
        """)

        # Follow-up events waiting to happen on (or after) a given day.
        db.execute("""
            CREATE TABLE IF NOT EXISTS scheduled (
                game_id INTEGER NOT NULL,
                event_id TEXT,
                day INTEGER
            )
        """)
        db.execute("CREATE INDEX IF NOT EXISTS scheduled_game ON scheduled (game_id, day)")

        # Lasting marks: resting points moved by choices (engine/marks.py).
        db.execute("""
            CREATE TABLE IF NOT EXISTS marks (
                game_id INTEGER NOT NULL,
                stat TEXT,
                progress REAL,
                shift INTEGER,
                PRIMARY KEY (game_id, stat)
            )
        """)

        # What the character's choices say about them (engine/conduct.py).
        db.execute("""
            CREATE TABLE IF NOT EXISTS conduct (
                game_id INTEGER NOT NULL,
                scale TEXT,
                score INTEGER,
                PRIMARY KEY (game_id, scale)
            )
        """)

        # The death the character narrowly missed (engine/mishaps.py).
        db.execute("""
            CREATE TABLE IF NOT EXISTS close_shaves (
                game_id INTEGER PRIMARY KEY,
                cause TEXT,
                day INTEGER
            )
        """)

        # The steps of a life ambition already done (engine/ambitions.py).
        db.execute("""
            CREATE TABLE IF NOT EXISTS ambition_steps (
                game_id INTEGER NOT NULL,
                ambition TEXT,
                step INTEGER,
                day INTEGER,
                PRIMARY KEY (game_id, ambition, step)
            )
        """)

        # Which choice brought something about ("flag:famous", "event:some_id"),
        # and the days that followed from an earlier choice (engine/consequences.py).
        db.execute("""
            CREATE TABLE IF NOT EXISTS causes (
                game_id INTEGER NOT NULL,
                cause TEXT,
                day INTEGER,
                event_id TEXT,
                event_title TEXT,
                option_label TEXT,
                picked_by TEXT,
                PRIMARY KEY (game_id, cause)
            )
        """)
        db.execute("""
            CREATE TABLE IF NOT EXISTS links (
                game_id INTEGER NOT NULL,
                day INTEGER,
                event_id TEXT,
                event_title TEXT,
                cause_day INTEGER,
                cause_title TEXT,
                cause_option TEXT
            )
        """)
        db.execute("CREATE INDEX IF NOT EXISTS links_game ON links (game_id, day)")

        db.execute("""
            CREATE TABLE IF NOT EXISTS votes (
                game_id INTEGER,
                day INTEGER,
                user_id INTEGER,
                option INTEGER,
                PRIMARY KEY (game_id, day, user_id)
            )
        """)

        # Everyone who has voted in any game, by their permanent Discord
        # user id. The name is their username, refreshed every time they
        # vote. Shared by all games: it's only a name.
        db.execute("""
            CREATE TABLE IF NOT EXISTS voters (
                user_id INTEGER PRIMARY KEY,
                name TEXT
            )
        """)

        # What each voter did in the current life, for the voter awards.
        db.execute("""
            CREATE TABLE IF NOT EXISTS voter_stats (
                game_id INTEGER,
                user_id INTEGER,
                days INTEGER DEFAULT 0,
                backed_winner INTEGER DEFAULT 0,
                deadly INTEGER DEFAULT 0,
                lucky INTEGER DEFAULT 0,
                jinxed INTEGER DEFAULT 0,
                fate INTEGER DEFAULT 0,
                interactions INTEGER DEFAULT 0,
                tokens INTEGER DEFAULT 0,
                favour INTEGER DEFAULT 0,
                blessings INTEGER DEFAULT 0,
                curses INTEGER DEFAULT 0,
                backfired INTEGER DEFAULT 0,
                PRIMARY KEY (game_id, user_id)
            )
        """)

        # Who pressed the lucky token button in today's poll.
        db.execute("""
            CREATE TABLE IF NOT EXISTS lucky_votes (
                game_id INTEGER,
                day INTEGER,
                user_id INTEGER,
                PRIMARY KEY (game_id, day, user_id)
            )
        """)

        # Votes on a finished life's epitaph.
        db.execute("""
            CREATE TABLE IF NOT EXISTS epitaph_votes (
                game_id INTEGER,
                life INTEGER,
                user_id INTEGER,
                option INTEGER,
                PRIMARY KEY (game_id, life, user_id)
            )
        """)

        db.execute("""
            CREATE TABLE IF NOT EXISTS game_state (
                game_id INTEGER PRIMARY KEY,
                active INTEGER DEFAULT 0,
                current_event TEXT,
                channel_id INTEGER,
                message_id INTEGER,
                ends_at TEXT,
                omen TEXT,
                pace INTEGER DEFAULT 2,
                vetoed TEXT DEFAULT '',
                epitaph TEXT,
                epitaph_message INTEGER,
                recap_day INTEGER DEFAULT 0,
                -- The shop (/shop): visits allowed a day, today's visits,
                -- and the open shop poll (its items, message and end).
                shop_limit INTEGER DEFAULT 1,
                shop_date TEXT,
                shop_uses INTEGER DEFAULT 0,
                shop_visit INTEGER DEFAULT 0,
                shop_items TEXT,
                shop_message INTEGER,
                shop_ends_at TEXT,
                -- The same for activities (/activity, /activitylimit).
                activity_limit INTEGER DEFAULT 1,
                activity_date TEXT,
                activity_uses INTEGER DEFAULT 0,
                activity_visit INTEGER DEFAULT 0,
                activity_items TEXT,
                activity_message INTEGER,
                activity_ends_at TEXT,
                -- And for moving house (/home, /homelimit).
                home_limit INTEGER DEFAULT 1,
                home_date TEXT,
                home_uses INTEGER DEFAULT 0,
                home_visit INTEGER DEFAULT 0,
                home_items TEXT,
                home_message INTEGER,
                home_ends_at TEXT
            )
        """)

        # What the channel is saving up for in the shop, and how long the
        # character has lived with their parents as a grown-up.
        db.execute(
            "CREATE TABLE IF NOT EXISTS savings (game_id INTEGER PRIMARY KEY,"
            " choice_key TEXT, label TEXT, price INTEGER)"
        )
        db.execute("CREATE TABLE IF NOT EXISTS parents (game_id INTEGER PRIMARY KEY, days REAL)")

        # Votes in the shop and activity votes, by visit number
        # (game_state.shop_visit, activity_visit).
        for table in ("shop_votes", "activity_votes", "home_votes"):
            db.execute(f"""
                CREATE TABLE IF NOT EXISTS {table} (
                    game_id INTEGER,
                    visit INTEGER,
                    user_id INTEGER,
                    option INTEGER,
                    PRIMARY KEY (game_id, visit, user_id)
                )
            """)

        # The character's stats at the end of each day of the current
        # life, for the weekly recap.
        db.execute("""
            CREATE TABLE IF NOT EXISTS daily_stats (
                game_id INTEGER,
                day INTEGER,
                happiness INTEGER,
                health INTEGER,
                fitness INTEGER,
                intelligence INTEGER,
                academics INTEGER,
                job_performance INTEGER,
                social INTEGER,
                money INTEGER,
                stress INTEGER,
                PRIMARY KEY (game_id, day)
            )
        """)

        # The character's standing with each faction (engine/factions.py),
        # for the current life.
        db.execute("""
            CREATE TABLE IF NOT EXISTS reputation (
                game_id INTEGER,
                faction TEXT,
                standing INTEGER,
                PRIMARY KEY (game_id, faction)
            )
        """)

        # The recurring cast (engine/data/cast.py): who they are, how they
        # feel about the character (-5 to 5) and whether they've met
        # (0 not yet, 1 met, -1 gone). A new table needs no new schema
        # version: old files simply gain it.
        db.execute("""
            CREATE TABLE IF NOT EXISTS cast_members (
                game_id INTEGER,
                role TEXT,
                name TEXT,
                opinion INTEGER DEFAULT 0,
                met INTEGER DEFAULT 0,
                PRIMARY KEY (game_id, role)
            )
        """)

        # Wants and fears (kind "want" or "fear"): the current ones have
        # no outcome yet. A new table needs no new schema version: old
        # files simply gain it.
        db.execute("""
            CREATE TABLE IF NOT EXISTS wishes (
                game_id INTEGER NOT NULL,
                kind TEXT,
                wish TEXT,
                until_day INTEGER,
                outcome TEXT
            )
        """)
        db.execute("CREATE INDEX IF NOT EXISTS wishes_game ON wishes (game_id, kind)")

        # Moodlets: the last day each mood flag (mood_...) lasts. A new
        # table needs no new schema version: old files simply gain it.
        db.execute("""
            CREATE TABLE IF NOT EXISTS moodlets (
                game_id INTEGER,
                flag TEXT,
                until_day INTEGER,
                PRIMARY KEY (game_id, flag)
            )
        """)

        # Life experiences (engine/experiences.py): things that happened
        # and stay true for the life, and the day each happened. A new
        # table needs no new schema version.
        # A town that moves without you (engine/town_ties.py): pals, feuds
        # and couples among the cast. A new table needs no new schema version.
        db.execute("""
            CREATE TABLE IF NOT EXISTS town_ties (
                game_id INTEGER,
                first TEXT,
                second TEXT,
                tie TEXT,
                day INTEGER,
                PRIMARY KEY (game_id, first, second)
            )
        """)

        # Something on their mind (engine/thoughts.py): how long each
        # thought is dwelt on. A new table needs no new schema version.
        db.execute("""
            CREATE TABLE IF NOT EXISTS thoughts (
                game_id INTEGER,
                thought TEXT,
                until_day INTEGER,
                PRIMARY KEY (game_id, thought)
            )
        """)

        db.execute("""
            CREATE TABLE IF NOT EXISTS experiences (
                game_id INTEGER,
                experience TEXT,
                day INTEGER,
                PRIMARY KEY (game_id, experience)
            )
        """)

        # The mischievous demon (engine/demon.py): the day of the last big
        # change in the life. A new table needs no new schema version.
        db.execute("""
            CREATE TABLE IF NOT EXISTS demon (
                game_id INTEGER PRIMARY KEY,
                last_change INTEGER
            )
        """)

        # The witch's stolen powers (engine/witch.py): who the frog option
        # was aimed at. A new table needs no new schema version.
        db.execute("""
            CREATE TABLE IF NOT EXISTS frog_targets (
                game_id INTEGER,
                day INTEGER,
                event_id TEXT,
                role TEXT,
                PRIMARY KEY (game_id, day, event_id)
            )
        """)

        # The henchperson (engine/henchperson.py): their name and loyalty.
        # A new table needs no new schema version.
        db.execute("""
            CREATE TABLE IF NOT EXISTS henchperson (
                game_id INTEGER PRIMARY KEY,
                name TEXT,
                loyalty INTEGER
            )
        """)

        # Spreading disasters (engine/disasters.py): how far each has
        # spread. A new table needs no new schema version.
        db.execute("""
            CREATE TABLE IF NOT EXISTS disasters (
                game_id INTEGER,
                disaster TEXT,
                level INTEGER,
                PRIMARY KEY (game_id, disaster)
            )
        """)

        # Investing (engine/investments.py): what each pot is worth.
        # A new table needs no new schema version.
        db.execute("""
            CREATE TABLE IF NOT EXISTS investments (
                game_id INTEGER,
                pot TEXT,
                value REAL,
                PRIMARY KEY (game_id, pot)
            )
        """)

        # Channel moments (engine/moments.py): players' guesses for the
        # open poll (/predict), and the last high-stakes poll (the day
        # and the local date it was posted). New tables need no new
        # schema version.
        db.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                game_id INTEGER,
                day INTEGER,
                user_id INTEGER,
                guess TEXT,
                PRIMARY KEY (game_id, day, user_id)
            )
        """)
        db.execute("""
            CREATE TABLE IF NOT EXISTS high_stakes (
                game_id INTEGER PRIMARY KEY,
                day INTEGER,
                date TEXT
            )
        """)

        # What players spent their personal tokens on (engine/tokens.py),
        # in the current life. until_day is a spell's last day.
        db.execute("""
            CREATE TABLE IF NOT EXISTS token_actions (
                game_id INTEGER,
                day INTEGER,
                user_id INTEGER,
                action TEXT,
                target TEXT,
                until_day INTEGER
            )
        """)

        # Pictures the admin gave characters with /portrait (engine/data/
        # portraits.py): a saved file's path or an https link. They stay
        # from one life to the next.
        db.execute("""
            CREATE TABLE IF NOT EXISTS portrait_pictures (
                game_id INTEGER,
                portrait TEXT,
                image TEXT,
                PRIMARY KEY (game_id, portrait)
            )
        """)

        # Who has appeared in the current life (for /gallery), one row for
        # each name a character went by (two partners are two rows).
        db.execute("""
            CREATE TABLE IF NOT EXISTS appearances (
                game_id INTEGER,
                portrait TEXT,
                name TEXT,
                first_day INTEGER,
                times INTEGER DEFAULT 1,
                PRIMARY KEY (game_id, portrait, name)
            )
        """)

        db.execute(f"PRAGMA user_version = {SCHEMA_VERSION}")
