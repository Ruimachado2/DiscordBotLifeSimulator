"""
Saving up in the shop, and the parents losing patience with a grown-up
who won't leave home. Numbers in data/home.py.
"""

import database

from .conditional_stats import has_job
from .data.emojis import EMOJI
from .data.home import (
    AGE_PARENTS_WANT_YOU_OUT,
    PARENT_BOARD_DAYS,
    PARENT_BOARD_PER_DAY,
    PARENT_LOCKS_DAYS,
    PARENT_LOCKS_EVENT,
    PARENT_LOCKS_NEWS,
    PARENT_RULES_DAYS,
    PARENT_RULES_TOLL_PER_DAY,
    PARENT_STEPS,
    PATIENCE_USED_PER_DAY_HELPING,
    PAYING_BOARD_FLAG,
)
from .effects import resolve_sets
from .places import is_home
from .types import Character, DayReport, Upkeep


def savings_text(character: Character) -> str:
    """e.g. "Saving for Piano: 80 of 150 money", or "" with no goal."""

    goal = database.get_savings_goal()

    if not goal:
        return ""

    _, label, price = goal
    saved = max(0, min(price, character["money"]))
    filled = saved * 10 // price if price else 10
    ready = " Ready to buy!" if saved >= price else ""
    bar = "■" * filled + "□" * (10 - filled)
    return f"{EMOJI.MONEY} Savings goal ({label}): {bar} {saved} of {price}.{ready}"


def _tries_patience(character: Character) -> bool:
    return (
        character["living"] == "parents"
        and character["age"] >= AGE_PARENTS_WANT_YOU_OUT
        and "student" not in character["flags"]
        and is_home(character)
    )


def parents_upkeep(character: Character) -> list[Upkeep]:
    """What annoyed parents cost a grown-up still at home, each day."""

    if not _tries_patience(character):
        return []

    days = database.get_parent_days()
    lines: list[Upkeep] = []
    paying = PAYING_BOARD_FLAG in character["flags"]

    if days >= PARENT_BOARD_DAYS and not paying and character["money"] > 0:
        board = min(PARENT_BOARD_PER_DAY, character["money"])
        lines.append(("Board for your parents", {"money": -board}))

    if days >= PARENT_RULES_DAYS:
        lines.append(("House rules", dict(PARENT_RULES_TOLL_PER_DAY)))

    return lines


def update_parents(report: DayReport) -> None:
    """A night's patience used up: news and an event at each step, then the locks."""

    character = database.get_character()

    if character["living"] != "parents":
        database.set_parent_days(0)
        return

    if not _tries_patience(character):
        return

    helping = has_job(character) or PAYING_BOARD_FLAG in character["flags"]
    before = database.get_parent_days()
    days = before + (PATIENCE_USED_PER_DAY_HELPING if helping else 1)
    database.set_parent_days(days)
    tomorrow = character["day"]

    for step, news, event_id in PARENT_STEPS:
        if before < step <= days:
            report["story_news"].append(news)
            database.schedule_event(event_id, tomorrow)

    if days >= PARENT_LOCKS_DAYS:
        moved = resolve_sets({"living": "shared"}, character)
        database.set_character(
            living="shared",
            flags=[f for f in character["flags"] if f"-{f}" not in moved.get("flags", [])],
        )
        database.set_parent_days(0)
        report["story_news"].append(PARENT_LOCKS_NEWS)
        database.schedule_event(PARENT_LOCKS_EVENT, tomorrow)
