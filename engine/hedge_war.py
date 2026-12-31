"""
The War of the Wheelie Bins (data/hedge_war.py): a weapon helps the
battles it suits, and the war record (battles won and lost, and whether
the character came armed) sways the vote at the Street Summit. The record
is read from the history, so nothing extra is saved.
"""

import database

from .data.hedge_war import (
    WAR_ARMED_SCORE,
    WAR_BATTLES,
    WAR_BONUS_MAX,
    WAR_SCORE_PER_ROLL_POINT,
    WAR_SUMMIT_CARD,
    WAR_SUMMIT_CLAIMS,
    WAR_WEAPON_BONUS,
    WAR_WEAPON_HELPS,
    WAR_WEAPONS,
)
from .data.past import OUTCOME_WORDS
from .types import Character, Event, Modifier, Option


def battles(word: str) -> list[str]:
    """The battle cards that went this way ("win" or "loss") in this life."""

    return [
        card for card in WAR_BATTLES if database.has_happened(card, outcomes=OUTCOME_WORDS[word])
    ]


def war_score(character: Character) -> int:
    """The war record as one number: above 0 is a good war."""

    won, lost = (sum(WAR_BATTLES[card] for card in battles(word)) for word in ("win", "loss"))
    armed = any(flag in character["flags"] for flag in WAR_WEAPONS)

    return won - lost + (WAR_ARMED_SCORE if armed else -WAR_ARMED_SCORE)


def summit_bonus(character: Character) -> int:
    """What the war record is worth when claiming the street."""

    bonus = int(war_score(character) / WAR_SCORE_PER_ROLL_POINT)

    return max(-WAR_BONUS_MAX, min(WAR_BONUS_MAX, bonus))


def war_modifiers(option: Option, character: Character) -> list[Modifier]:
    """The weapons' help in a battle, or the war record's sway at the summit."""

    card, key = option.get("event_id", ""), option.get("key", "")

    if card == WAR_SUMMIT_CARD and key in WAR_SUMMIT_CLAIMS:
        bonus = summit_bonus(character)
        return [("Your war record", bonus)] if bonus else []

    return [
        (WAR_WEAPONS[flag], WAR_WEAPON_BONUS)
        for flag in WAR_WEAPON_HELPS.get((card, key), ())
        if flag in character["flags"]
    ]


def war_values(event: Event, character: Character) -> dict[str, str]:
    """What {war_record} becomes on the summit card."""

    if event["id"] != WAR_SUMMIT_CARD:
        return {}

    won, lost = len(battles("win")), len(battles("loss"))
    armed = any(flag in character["flags"] for flag in WAR_WEAPONS)
    came = "you came armed" if armed else "you came empty-handed"

    return {"war_record": f"battles won **{won}**, lost **{lost}**, and {came}"}
