"""
Wanted (data/wanted.py): people the character has wronged hunt them
for the rest of the life. A "wanted_<hunter>" flag marks it. While it's
set, the day's event may be an ambush card ("ambush": "<hunter>",
events/wanted/) instead, and every ambush survived makes the next one
likelier. Some hunters also close a menu: a wanted shoplifter can't
open /shop.
"""

import random

import database
from events import EVENTS

from .data.emojis import EMOJI
from .data.wanted import (
    AMBUSH_BASE_CHANCE,
    AMBUSH_CHANCE_PER_ESCAPE,
    AMBUSH_MAX_CHANCE,
    CLEAR_ANY_WANTED_FLAG,
    HUNTERS,
)
from .options import meets_conditions, real_options
from .stages import fits_age, fits_form
from .storyteller import trouble_factor
from .types import Character, Event

WANTED_PREFIX = "wanted_"


def wanted_flag(hunter: str) -> str:
    return f"{WANTED_PREFIX}{hunter}"


def hunters_after(character: Character) -> list[str]:
    """The hunters after the character right now, in HUNTERS order."""

    flags = set(character.get("flags", []))
    return [hunter for hunter in HUNTERS if wanted_flag(hunter) in flags]


def resolve_wanted(flag_changes: list[str], character: Character) -> list[str]:
    """A card's flag changes, with "-wanted_any" swapped for one per hunter after them."""

    clear_any = f"-{CLEAR_ANY_WANTED_FLAG}"

    if clear_any not in flag_changes:
        return flag_changes

    others = [change for change in flag_changes if change != clear_any]
    return others + [f"-{wanted_flag(hunter)}" for hunter in hunters_after(character)]


def ambush_cards(hunter: str) -> list[Event]:
    return [event for event in EVENTS if event.get("ambush") == hunter]


def ambush_chance(hunter: str, character: Character) -> float:
    """
    The chance (0 to 1) that this hunter strikes today: more for every
    ambush by them the character has already lived through, and more
    for a character who is easy to spot.
    """

    survived = database.count_events(event["id"] for event in ambush_cards(hunter))
    spotted = sum(
        extra
        for flag, extra in HUNTERS[hunter].get("easier_to_find", {}).items()
        if flag in character.get("flags", [])
    )
    chance = AMBUSH_BASE_CHANCE + survived * AMBUSH_CHANCE_PER_ESCAPE + spotted
    return min(AMBUSH_MAX_CHANCE, chance * trouble_factor(character))


def ambush_event(character: Character) -> Event | None:
    """Roll for an ambush today, hunter by hunter. Returns the card, or None."""

    for hunter in hunters_after(character):
        if random.random() >= ambush_chance(hunter, character):
            continue

        cards = [
            event
            for event in ambush_cards(hunter)
            if fits_age(event, character["age"])
            and fits_form(event, character)
            and meets_conditions(event.get("conditions"), character)
            and len(real_options(event, character)) >= 2
        ]

        if cards:
            return random.choices(cards, weights=[e.get("weight", 1) for e in cards])[0]

    return None


def closed_menu(kind: str, character: Character) -> str | None:
    """Why a hunter keeps the character out of this menu ("shop"), or None."""

    for hunter in hunters_after(character):
        if HUNTERS[hunter].get("closes") == kind:
            return HUNTERS[hunter].get("closed_text", f"{HUNTERS[hunter]['name']} won't allow it.")

    return None


def wanted_text(character: Character) -> str | None:
    """Who's hunting the character and how likely an ambush is, in a line (None if nobody)."""

    hunters = hunters_after(character)

    if not hunters:
        return None

    return f"{EMOJI.WANTED} Wanted by " + ", ".join(
        f"{HUNTERS[h]['emoji']} {HUNTERS[h]['name']} ({round(ambush_chance(h, character) * 100)}% ambush)"
        for h in hunters
    )
