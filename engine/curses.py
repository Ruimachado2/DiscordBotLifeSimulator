"""
Curse a friend: a voter spends one of the community's tokens to put a
curse (data/curses.py) on the character, once per voter per life. The
curse works like a trait until it wears off, or until a natural 20
breaks it.
"""

from typing import cast

import database

from .data.curses import CURSE_BREAKS_ON, CURSES
from .effects import apply_flag_changes
from .types import Character, CurseRow, RollResult


def cast_curses() -> list[CurseRow]:
    """Every curse cast in this life."""

    return cast(list[CurseRow], database.get_curses())


def active_curses(character: Character) -> list[CurseRow]:
    """The curses on the character now."""

    return [row for row in cast_curses() if row["until_day"] >= character["day"]]


def curse_problem(curse: str, user_id: int, character: Character, require_vote: bool) -> str:
    """Why this voter can't cast this curse now, or "" if they can."""

    if not character["alive"]:
        return "The character is dead. Even curses have limits."
    if curse not in CURSES:
        return "There's no such curse."
    if character["tokens"] < 1:
        return "A curse costs a community token, and the community has none."
    if any(row["curse"] == curse for row in active_curses(character)):
        return f"The character already has the {CURSES[curse]['name']}."
    if any(row["user_id"] == user_id for row in cast_curses()):
        return "You've already cursed this life. One curse per voter per life."
    if require_vote and not any(
        row["user_id"] == user_id and row["days"] for row in database.get_voter_stats()
    ):
        return "Only people who have voted in this life can curse it."

    return ""


def cast_curse(curse: str, user_id: int, require_vote: bool = True) -> str:
    """
    Cast a curse for a voter: spends a community token, adds the curse's
    flag and records who cast it. Returns a problem, or "" if it worked.
    require_vote: the voter must have voted in this life (the playtester
    skips that).
    """

    character = database.get_character()
    problem = curse_problem(curse, user_id, character, require_vote)

    if problem:
        return problem

    database.set_character(
        tokens=character["tokens"] - 1,
        flags=apply_flag_changes(character["flags"], [curse]),
    )
    database.add_curse(curse, user_id, character["day"] + CURSES[curse]["days"] - 1)

    return ""


def update_curses(result: RollResult | None) -> tuple[list[str], bool]:
    """
    At the end of the day: a natural 20 breaks every curse, and curses
    past their last day wear off. Returns (curses ended, broken by a 20).
    """

    character = database.get_character()
    broken = result is not None and result["roll"] == CURSE_BREAKS_ON
    flags = [flag for flag in character["flags"] if flag in CURSES]
    lasting = set() if broken else {row["curse"] for row in active_curses(character)}
    ended = [flag for flag in flags if flag not in lasting]

    for curse in ended:
        database.end_curse(curse)

    if ended:
        database.set_character(
            flags=apply_flag_changes(character["flags"], [f"-{c}" for c in ended])
        )

    return ended, broken and bool(ended)


def curses_text(character: Character) -> list[str]:
    """The curses on the character, one line each, with who cast them."""

    lines = []

    for row in active_curses(character):
        curse = CURSES[row["curse"]]
        left = row["until_day"] - character["day"] + 1
        lines.append(
            f"{curse['emoji']} {curse['name']} ({curse['description']}), "
            f"cast by {row['name'] or 'someone'}: {left} day(s) left"
        )

    return lines
