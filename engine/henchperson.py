"""
The henchperson (data/henchperson.py): hired through /activity, they
take the fall for the character's failures until their loyalty runs
out, and die in their place on a deadly natural 1.

day.py calls take_the_fall() right after the roll, and sync_henchperson()
on the new day (menus.py too, after a hire). {hench} in card text is
their name (names.py).
"""

import random

import database

from .data.constants import HIGH_FAILURE
from .data.emojis import EMOJI
from .data.henchperson import (
    HENCH_FLAG,
    HENCH_LOYALTY_DOWN,
    HENCH_LOYALTY_MAX,
    HENCH_LOYALTY_UP,
    HENCH_NAMES,
    HENCH_STARTING_LOYALTY,
    MONEY_HENCH_TAKES_ON_QUITTING,
)
from .effects import apply_flag_changes
from .rolls import narrative
from .types import Character, Henchperson, Option, RollResult


def sync_henchperson(character: Character) -> Henchperson | None:
    """
    The character's henchperson, kept in step with the flags: hired
    (has_henchperson, given a name), fired (the flag gone), and loyalty
    changed by the HENCH_LOYALTY_UP/DOWN flags, which are used up.
    """

    flags = character["flags"]
    hench = database.get_henchperson()

    if HENCH_FLAG not in flags:
        if hench:
            database.drop_henchperson()
        return None

    if hench is None:
        hench = {"name": random.choice(HENCH_NAMES), "loyalty": HENCH_STARTING_LOYALTY}

    change = flags.count(HENCH_LOYALTY_UP) - flags.count(HENCH_LOYALTY_DOWN)

    if HENCH_LOYALTY_UP in flags or HENCH_LOYALTY_DOWN in flags:
        database.set_character(
            flags=apply_flag_changes(flags, [f"-{HENCH_LOYALTY_UP}", f"-{HENCH_LOYALTY_DOWN}"])
        )

    hench["loyalty"] = max(0, min(HENCH_LOYALTY_MAX, hench["loyalty"] + change))
    database.set_henchperson(hench["name"], hench["loyalty"])

    if hench["loyalty"] <= 0:
        _leave()
        return None

    return hench


def _leave(flags: list[str] | None = None) -> None:
    """The henchperson is gone: drop them and their flag (plus any flags given)."""

    database.drop_henchperson()
    character = database.get_character()
    database.set_character(
        flags=apply_flag_changes(character["flags"], [f"-{HENCH_FLAG}", *(flags or [])])
    )


def take_the_fall(option: Option, result: RollResult, character: Character) -> str | None:
    """
    On a failure or a natural 1, the henchperson takes the hit: only the
    option's costs happen to the character. They lose a point of loyalty
    and quit (with some petty cash) at 0. On a deadly natural 1 they die
    instead. Changes result in place; returns what happened.
    """

    hench = sync_henchperson(character)

    if hench is None or result["level"] > HIGH_FAILURE:
        return None

    name = hench["name"]
    result["effects"] = dict(result["costs"])
    result["roll_changes"] = {}

    if result["deadly"]:
        result["deadly"] = None
        result["narrative"] = "\n\n".join(
            text
            for text in (
                result["second_thought"],
                narrative(option, result["level"], character=character),
            )
            if text
        )
        _leave(["hench_died_for_you"])
        return f"{EMOJI.HENCHPERSON} {name} threw themselves in the way. They didn't get up. You live, because of them."

    hench["loyalty"] -= 1

    if hench["loyalty"] <= 0:
        _leave()
        database.update_character({"money": -MONEY_HENCH_TAKES_ON_QUITTING})
        return (
            f"{EMOJI.HENCHPERSON} {name} took the fall one last time, then quit on the spot "
            f"and took {MONEY_HENCH_TAKES_ON_QUITTING} money of petty cash with them."
        )

    database.set_henchperson(name, hench["loyalty"])
    return f"{EMOJI.HENCHPERSON} {name} took the fall for you (loyalty {hench['loyalty']} left)."
