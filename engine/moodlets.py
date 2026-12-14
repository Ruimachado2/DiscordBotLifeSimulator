"""
Moodlets: moods that wear off. The mood is a mood_ flag on the
character (so cards give and test it like any flag), and the database
remembers the last day it lasts. Two moods at once can fuse into a
third (COMBOS in data/moodlets.py).
"""

import database

from .data.moodlets import COMBOS, MOODLETS
from .effects import apply_flag_changes
from .types import Character, Moodlet


def is_mood(flag: str) -> bool:
    return flag.lstrip("-") in MOODLETS


def moodlets_of(character: Character) -> list[tuple[str, Moodlet, int]]:
    """
    The character's moods as (flag, moodlet, days left), shortest first.
    The days left count today.
    """

    ends = database.get_moodlets()
    moods = [
        (flag, MOODLETS[flag], max(1, ends.get(flag, 0) - character["day"] + 1))
        for flag in character["flags"]
        if flag in MOODLETS
    ]

    return sorted(moods, key=lambda mood: mood[2])


def sync_moodlets(gained: list[str], starts: int) -> list[tuple[str, str, str]]:
    """
    Bring the mood days up to date after flags changed: moods just
    gained (again) start their days, moods taken away are forgotten,
    and two moods that fuse become a third. Returns the fusions, as
    (mood, mood, new mood).

    starts is the first day the new moods count: tomorrow for the day's
    event (today's poll is over), today for a menu (today's poll is
    still to come).
    """

    character = database.get_character()
    ends = database.get_moodlets()

    def last_day(flag: str) -> int:
        return starts + MOODLETS[flag]["days"] - 1

    for flag in gained:
        if flag in MOODLETS:
            ends[flag] = last_day(flag)
            database.set_moodlet(flag, ends[flag])

    combos: list[tuple[str, str, str]] = []
    flags = set(character["flags"])

    for (first, second), (fused, _) in COMBOS.items():
        if first in flags and second in flags:
            flags = set(apply_flag_changes(flags, [f"-{first}", f"-{second}", fused]))
            database.set_moodlet(fused, last_day(fused))
            combos.append((first, second, fused))

    if combos:
        database.set_character(flags=sorted(flags))

    # Moods without days (an old save) get their usual length, and days
    # of moods that were taken away are forgotten.
    for flag in flags:
        if flag in MOODLETS and flag not in ends and not any(c[2] == flag for c in combos):
            database.set_moodlet(flag, last_day(flag))

    for flag in database.get_moodlets():
        if flag not in flags:
            database.drop_moodlet(flag)

    return combos


def expire_moodlets() -> list[str]:
    """Take away the moods that have worn off by today. Returns their flags."""

    character = database.get_character()
    ended = [
        flag
        for flag, last_day in database.get_moodlets().items()
        if last_day < character["day"] and flag in character["flags"]
    ]

    for flag in database.get_moodlets():
        if flag in ended or flag not in character["flags"]:
            database.drop_moodlet(flag)

    if ended:
        database.set_character(
            flags=apply_flag_changes(character["flags"], [f"-{flag}" for flag in ended])
        )

    return ended


def combo_text(combo: tuple[str, str, str]) -> str:
    """What happened when two moods fused, in a line."""

    first, second, fused = combo
    mood = MOODLETS[fused]
    return f"{COMBOS[(first, second)][1]}: {mood['emoji']} **{mood['name']}**"
