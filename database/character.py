"""
The character: reading it, changing its stats and fields, and ageing it.
"""

import sqlite3
from typing import TYPE_CHECKING, cast

from .connection import connect, current_game, remembered

if TYPE_CHECKING:
    # Only for type checks: importing the engine here for real would be circular.
    from engine.types import Character

# Stats kept between 0 and 100. Money has no limit (and can go into debt).
BOUNDED_STATS = (
    "happiness",
    "health",
    "fitness",
    "intelligence",
    "academics",
    "job_performance",
    "social",
    "stress",
)


def _copy_character(character):
    return {**character, "flags": character["flags"].copy()}


@remembered(_copy_character)
def get_character() -> "Character":
    with connect() as db:
        db.row_factory = sqlite3.Row
        row = db.execute("SELECT * FROM character WHERE game_id = ?", (current_game(),)).fetchone()

    if row is None:
        raise RuntimeError(f"Game {current_game()} has no character: call open_game() first")

    result = dict(row)
    del result["game_id"]

    # Flags are stored as "a,b,c" and handed out as a sorted list.
    result["flags"] = sorted(f for f in (result["flags"] or "").split(",") if f)
    return cast("Character", result)


def update_character(effects):
    game = current_game()

    with connect() as db:
        for stat, amount in effects.items():
            if stat in BOUNDED_STATS:
                db.execute(
                    f"""
                    UPDATE character
                    SET {stat} = MAX(0, MIN(100, {stat} + ?))
                    WHERE game_id = ?
                    """,
                    (amount, game),
                )
            elif stat == "money":
                db.execute(
                    "UPDATE character SET money = money + ? WHERE game_id = ?", (amount, game)
                )


def advance_day(days_per_year, ages=True):
    """
    Move to the next day. The character turns a year older once
    days_per_year days have passed at their current age (year_day
    counts them), so each life stage can age at its own speed.
    ages=False moves only the day on (where time stands still).
    """

    with connect() as db:
        if not ages:
            db.execute("UPDATE character SET day = day + 1 WHERE game_id = ?", (current_game(),))
            return

        db.execute(
            """
            UPDATE character
            SET day = day + 1,
                age = age + (CASE WHEN year_day + 1 >= ? THEN 1 ELSE 0 END),
                year_day = (CASE WHEN year_day + 1 >= ? THEN 0
                            ELSE year_day + 1 END)
            WHERE game_id = ?
        """,
            (days_per_year, days_per_year, current_game()),
        )


def set_character(**values):
    """Set character fields directly (flags as a list of names)."""

    allowed = {
        "age",
        "day",
        "happiness",
        "health",
        "fitness",
        "intelligence",
        "academics",
        "job_performance",
        "social",
        "money",
        "stress",
        "income",
        "living",
        "alive",
        "cause_of_death",
        "flags",
        "year_day",
        "vote_streak",
        "life",
        "fate_seed",
        "partner",
        "children",
        "pets",
        "form",
        "form_day",
        "life_name",
        "life_image",
        "tokens",
        "cast_names",
        "personality",
        "momentum",
        "leanings",
        "partner_personality",
        "lovers",
        "gloom",
        "place",
        "place_day",
    }

    if "flags" in values:
        values["flags"] = ",".join(sorted(set(values["flags"])))

    game = current_game()

    with connect() as db:
        for key, value in values.items():
            if key in allowed:
                db.execute(f"UPDATE character SET {key} = ? WHERE game_id = ?", (value, game))
