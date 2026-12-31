"""
Spreading disasters (data/disasters.py): a fire, a flood, snails or a
rumour that grows every night until someone deals with it. A
"disaster_<id>" flag means it's happening; its level is saved in the
disasters table. day.py calls spread_disasters() with the daily upkeep.
"""

import random

import database

from .data.disasters import DISASTERS, DISASTERS_THAT_CANCEL_OUT, SPREAD_CHANCE
from .data.places import HOME
from .effects import apply_flag_changes
from .storyteller import trouble_factor
from .types import Character, Upkeep

PREFIX = "disaster_"
SPREAD_PREFIX = "spread_"
TWO_AT_ONCE = "had_two_disasters"


def disasters_of(character: Character) -> dict[str, int]:
    """
    The disasters happening now as {id: level}, kept in step with the
    flags: a new flag starts at level 1, a cleared one is forgotten, and
    "spread_<id>" flags from cards add a level each (and are used up).
    """

    flags = set(character["flags"])
    saved = database.get_disasters()
    levels: dict[str, int] = {}
    used: list[str] = []

    for disaster, data in DISASTERS.items():
        spread = f"{SPREAD_PREFIX}{disaster}"

        if spread in flags:
            used.append(f"-{spread}")

        if f"{PREFIX}{disaster}" not in flags:
            if disaster in saved:
                database.drop_disaster(disaster)
            continue

        needs = data.get("needs")

        if needs and needs not in flags:
            # The car or house has gone, and its trouble with it.
            used.append(f"-{PREFIX}{disaster}")
            database.drop_disaster(disaster)
            continue

        level = saved.get(disaster, 1) + (spread in flags)
        levels[disaster] = level

        if saved.get(disaster) != level:
            database.set_disaster(disaster, level)

    if used:
        database.set_character(flags=apply_flag_changes(character["flags"], used))

    return levels


def _end(disaster: str) -> None:
    database.drop_disaster(disaster)
    character = database.get_character()
    database.set_character(flags=apply_flag_changes(character["flags"], [f"-{PREFIX}{disaster}"]))


def spread_disasters(character: Character) -> tuple[list[Upkeep], list[str]]:
    """
    The night for every disaster: what it costs (as upkeep lines), and
    the news: spreading to a new place, the finale when it has spread
    everywhere, or a fire and a flood putting each other out.
    """

    upkeep: list[Upkeep] = []
    news: list[str] = []

    if character.get("place", HOME) != HOME:
        return upkeep, news  # home disasters wait while the character is away

    levels = disasters_of(character)

    if len(levels) >= 2 and TWO_AT_ONCE not in character["flags"]:
        # Remembered for the "Everything Is Fine" achievement.
        database.set_character(
            flags=apply_flag_changes(database.get_character()["flags"], [TWO_AT_ONCE])
        )

    if all(disaster in levels for disaster in DISASTERS_THAT_CANCEL_OUT):
        for disaster in DISASTERS_THAT_CANCEL_OUT:
            _end(disaster)
            del levels[disaster]
        fire_and_flood = "".join(
            DISASTERS[disaster]["emoji"] for disaster in DISASTERS_THAT_CANCEL_OUT
        )
        news.append(f"{fire_and_flood} The flood has put out the fire. Honestly, it's a win.")

    for disaster, level in levels.items():
        data = DISASTERS[disaster]
        places = data["spreads_to"]
        upkeep.append(
            (
                f"{data['emoji']} {data['name']} (it has reached {places[min(level, len(places)) - 1]})",
                {stat: amount * level for stat, amount in data["daily"].items()},
            )
        )

        if random.random() >= SPREAD_CHANCE * trouble_factor(character):
            continue

        if level >= len(places):
            news.append(f"{data['emoji']} {data['finale']}.")
            _finale(disaster)
            continue

        database.set_disaster(disaster, level + 1)
        news.append(f"{data['emoji']} {data['name']} has spread to {places[level]}!")

    return upkeep, news


def _finale(disaster: str) -> None:
    """It has spread everywhere: its finale happens, and it's over."""

    data = DISASTERS[disaster]
    _end(disaster)
    database.update_character(dict(data["finale_changes"]))

    if data.get("finale_sets"):
        database.set_character(**data["finale_sets"])

    if data.get("finale_flags"):
        character = database.get_character()
        database.set_character(
            flags=apply_flag_changes(character["flags"], data.get("finale_flags", []))
        )


def disasters_text(character: Character) -> str | None:
    """The disasters happening now, in a line for the status (None if there are none)."""

    saved = database.get_disasters()
    parts = []

    for disaster, data in DISASTERS.items():
        if f"{PREFIX}{disaster}" in character["flags"]:
            # A card can push it past the last place, until tonight's finale.
            level = min(saved.get(disaster, 1), len(data["spreads_to"]))
            parts.append(
                f"{data['emoji']} {data['name']}: has reached {data['spreads_to'][level - 1]} "
                f"({level}/{len(data['spreads_to'])})"
            )

    return " • ".join(parts) if parts else None
