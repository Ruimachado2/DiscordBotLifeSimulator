"""
The mischievous demon (data/demon.py): Pib moves in when life gets
stuck in a rut, plays a prank every night, sometimes offers to handle
the day's event himself, and doubles the money the event wins (and
adds a quarter to what it loses). He leaves at the next big change, or when a card in
events/demon/ gets rid of him.

day.py calls demon_money() on the day's effects, demon_pranks() with
the daily upkeep and update_demon() on the new day (with the day's
reaction triggers from crossovers.py); options.py adds
demon_option() to polls.
"""

import random
from typing import cast

import database

from .data.constants import MAX_OPTIONS, MENUS
from .data.demon import (
    DAYS_WITHOUT_CHANGE_TO_SUMMON_DEMON,
    DEMON_EMOJI,
    DEMON_FLAG,
    DEMON_LOSS_MULTIPLIER,
    DEMON_NAME,
    DEMON_OPTION,
    DEMON_OPTION_CHANCE,
    DEMON_WIN_MULTIPLIER,
    PRANKS,
)
from .effects import apply_flag_changes
from .types import Changes, Character, DayReport, Event, Option, Upkeep

# Fields whose change counts as a big change in the character's life.
BIG_CHANGE_FIELDS = ("partner", "income", "living", "children", "pets", "form", "place")


def demon_here(character: Character) -> bool:
    return DEMON_FLAG in character.get("flags", [])


def days_in_rut(character: Character) -> int:
    """Days since the last big change in this life."""

    last = database.get_last_change()
    return character["day"] - (last if last is not None else 1)


def demon_option(event: Event, character: Character, offered: int) -> Option | None:
    """
    Pib's option, on some polls while he's there. Decided from the
    life's fate seed, the day and the event, so it stays the same for
    the whole poll. offered is how many options the poll has already.
    """

    if (
        not demon_here(character)
        or event.get("no_vote")
        or any(event.get(kind) for kind in MENUS)
        or offered >= MAX_OPTIONS
    ):
        return None

    draw = random.Random(f"{character.get('fate_seed', 0)}:{character['day']}:{event['id']}:demon")

    if draw.random() >= DEMON_OPTION_CHANCE:
        return None

    option = cast(Option, dict(DEMON_OPTION))
    option["demon"] = True
    option["event_id"] = event["id"]
    option["category"] = event.get("category", "")
    return option


def demon_money(effects: Changes, character: Character) -> Changes:
    """
    The day's effects with Pib's gamble while he's there: money won is
    doubled, money lost goes up by a quarter.
    """

    money = effects.get("money")

    if not demon_here(character) or not money:
        return effects

    multiplier = DEMON_WIN_MULTIPLIER if money > 0 else DEMON_LOSS_MULTIPLIER
    return {**effects, "money": round(money * multiplier)}


def demon_pranks(character: Character) -> list[Upkeep]:
    """Tonight's prank, while Pib is there."""

    if not demon_here(character):
        return []

    text, changes = random.choice(PRANKS)
    return [(f"{DEMON_EMOJI} {text}", dict(changes))]


def big_change(report: DayReport, character_after: Character, triggers: list[str]) -> bool:
    """
    Did the character's life change in a big way today? triggers is the
    day's reaction triggers (crossovers.reaction_triggers): a mutation, a
    meltdown, a new lover... plus any change in BIG_CHANGE_FIELDS.
    """

    character_before = report["character_before"]
    return bool(triggers) or any(
        character_before[field] != character_after[field]  # type: ignore[literal-required]
        for field in BIG_CHANGE_FIELDS
    )


def update_demon(report: DayReport, character_after: Character, triggers: list[str]) -> list[str]:
    """
    On the new day: a big change resets the rut and sends Pib away; a
    card may have got rid of him; or, after DAYS_WITHOUT_CHANGE_TO_SUMMON_DEMON in a
    rut, he moves in. Returns what happened, for the day's news.
    """

    was_here = demon_here(report["character_before"])
    here = demon_here(character_after)

    if was_here and not here:
        # A card got rid of him.
        database.set_last_change(character_after["day"])
        return [f"{DEMON_EMOJI} {DEMON_NAME} is gone. The house feels very quiet."]

    if big_change(report, character_after, triggers):
        database.set_last_change(character_after["day"])

        if here:
            database.set_character(
                flags=apply_flag_changes(character_after["flags"], [f"-{DEMON_FLAG}"])
            )
            return [
                f"{DEMON_EMOJI} Life got interesting again, and {DEMON_NAME} got bored. "
                "He packs his tiny suitcase and leaves."
            ]

        return []

    if not here and days_in_rut(character_after) >= DAYS_WITHOUT_CHANGE_TO_SUMMON_DEMON:
        database.set_character(
            flags=apply_flag_changes(character_after["flags"], [DEMON_FLAG, "met_pib"])
        )
        return [
            f"{DEMON_EMOJI} After {days_in_rut(character_after)} days of the same old life, "
            f"{DEMON_NAME}, a minor demon of mild inconvenience, has moved in. "
            "He'll stay until something big changes."
        ]

    return []
