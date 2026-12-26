"""
The witch's stolen powers (data/witch.py): while the character has them,
every poll gets an option to turn somebody into a frog.

options.py adds frog_option() to polls.
"""

import random
from typing import cast

import database

from .cast import FEATURED
from .data.cast import CAST, MET
from .data.constants import MAX_OPTIONS, MENUS
from .data.places import HOME
from .data.witch import FROG_OPTION, STRANGERS, WHO, WITCH, WITCH_FLAG
from .stages import form_of
from .types import Character, Event, Option


def can_hex(event: Event, character: Character) -> bool:
    """
    Can the powers be used on this card? Not on a no-vote night or in a
    menu, not as a frog (or another form with only its own cards), and
    not away from home, where there are no cards for a frog.
    """

    return (
        WITCH_FLAG in character.get("flags", [])
        and not event.get("no_vote")
        and not any(event.get(kind) for kind in MENUS)
        and not form_of(character).get("own_events_only")
        and character.get("place", HOME) == HOME
    )


def pick_target(event: Event, character: Character) -> str:
    """
    The cast role to turn into a frog today, or "" for a stranger. Someone
    the card is about comes first. It's picked once and saved, so the poll
    and its results still name the same person after the cast has changed.
    """

    day, event_id = character["day"], event["id"]
    saved = database.get_frog_target(day, event_id)

    if saved is not None:
        return saved

    known = [
        role
        for role, person in database.get_cast().items()
        if role in CAST and role != WITCH and person["met"] == MET
    ]
    on_the_card = sorted(set(known) & FEATURED.get(event_id, set()))
    choices = on_the_card or sorted(known)
    draw = random.Random(f"{character.get('fate_seed', 0)}:{day}:{event_id}:witch")
    role = draw.choice(choices) if choices else ""
    database.save_frog_target(day, event_id, role)
    return role


def frog_option(event: Event, character: Character, offered: int) -> Option | None:
    """
    The "turn them into a frog" option, if the character can use it on
    this card. offered is how many options the poll has already.
    """

    if offered >= MAX_OPTIONS or not can_hex(event, character):
        return None

    role = pick_target(event, character)

    if role:
        who = database.get_cast()[role]["name"]
    else:
        draw = random.Random(f"{character.get('fate_seed', 0)}:{character['day']}:stranger")
        who = draw.choice(STRANGERS)

    option = cast(
        Option,
        {
            key: value.replace(WHO, who) if isinstance(value, str) else value
            for key, value in FROG_OPTION.items()
        },
    )

    if role:
        option["sets"] = {"cast": {role: "frog"}}

    option["event_id"] = event["id"]
    option["category"] = event.get("category", "")
    return option
