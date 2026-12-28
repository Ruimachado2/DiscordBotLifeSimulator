"""
The wager (events/wager/): the neighbour bets the character can't go
WAGER_DAYS days without doing something. The stake grows every day, and
picking a forbidden option on any poll loses it.
"""

import database

from .cast import apply_cast_changes
from .data.emojis import EMOJI
from .data.town_stories import (
    WAGER_CASHED_OUT,
    WAGER_DAYS,
    WAGER_DOUBLED,
    WAGER_DOUBLED_FACTOR,
    WAGER_HALFWAY_CARD,
    WAGER_HALFWAY_DAY,
    WAGER_LOSS,
    WAGER_ON,
    WAGER_PREFIX,
    WAGER_STAKE_PER_DAY,
    WAGER_WON,
    WAGERS,
)
from .effects import change_flags, money_cost
from .town_stories import book_story_card
from .types import Character, DayReport, Option


def wager_of(character: Character) -> str | None:
    """What the character has sworn not to do, or None without a wager."""

    return next((key for key in WAGERS if f"{WAGER_PREFIX}{key}" in character["flags"]), None)


def wager_days(character: Character) -> int:
    """Whole days since the bet was made."""

    offer = database.last_time("wager_offer")
    return max(0, character["day"] - offer["day"] - 1) if offer else 0


def _factor(character: Character) -> int:
    return WAGER_DOUBLED_FACTOR if WAGER_DOUBLED in character["flags"] else 1


def wager_stake(character: Character) -> int:
    """What Mr Pemberton owes if the character wins now."""

    return wager_days(character) * WAGER_STAKE_PER_DAY * _factor(character)


def breaks_wager(option: Option, character: Character) -> bool:
    """Would picking this lose the wager? The wager's own cards never do."""

    wager = wager_of(character)

    if wager is None or option.get("category") == "wager":
        return False

    if wager == "spend":
        return money_cost(option, character) > 0

    return option.get("difficulty") == wager


def _settle(money: int, *flags: str) -> None:
    """Pay up, shake hands (the neighbour enjoyed it either way) and forget the bet."""

    database.update_character({"money": money})
    change_flags(
        *(f"-{WAGER_PREFIX}{key}" for key in WAGERS),
        f"-{WAGER_ON}",
        f"-{WAGER_DOUBLED}",
        f"-{WAGER_CASHED_OUT}",
        *flags,
    )


def update_wager(report: DayReport, character: Character) -> list[str]:
    """See whether today's pick lost the wager, or whether it's been won."""

    wager = wager_of(character)

    if wager is None:
        return []

    option, before = report["option"], report["character_before"]

    # Only the channel can break a promise: fate's picks don't count.
    channel_chose = not report["fate"] and not report["no_vote"]

    if option and channel_chose and wager_of(before) and breaks_wager(option, before):
        # A lost bet empties the pockets but never makes a debt.
        loss = max(0, min(character["money"], WAGER_LOSS * _factor(character)))
        _settle(-loss)
        report["cast_changes"] += apply_cast_changes({"neighbour": "+1"})
        return [
            f"{EMOJI.WAGER} {WAGERS[wager]['caught']} Mr Pemberton steps out from behind the "
            f"hedge with his hand out. **The wager is lost** (−{loss} money), and he's delighted."
        ]

    stake = wager_stake(character)

    if WAGER_CASHED_OUT in character["flags"]:
        _settle(stake // 2)
        return [f"{EMOJI.WAGER} Mr Pemberton pays up half the stake: **+{stake // 2} money**."]

    if wager_days(character) >= WAGER_DAYS:
        _settle(stake, WAGER_WON)
        report["cast_changes"] += apply_cast_changes({"neighbour": "+1"})
        return [
            f"{EMOJI.WAGER} {WAGER_DAYS} days! **The wager is won** (+{stake} money). Mr Pemberton "
            "counts it out in coins, twice, and shakes your hand."
        ]

    if wager_days(character) >= WAGER_HALFWAY_DAY:
        book_story_card(WAGER_HALFWAY_CARD, character, in_days=0)

    return []


def wager_text(character: Character) -> str | None:
    """The wager so far, for the poll and the case file (None without one)."""

    wager = wager_of(character)

    if wager is None:
        return None

    return (
        f"**The Wager**: Mr Pemberton bets you can't keep a promise for {WAGER_DAYS} days: "
        f"{WAGERS[wager]['promise']}. {wager_days(character)} done, stake now "
        f"**{wager_stake(character)}** money. Break it and it costs up to "
        f"{WAGER_LOSS * _factor(character)}."
    )
