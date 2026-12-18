"""
The Phoenix Amulet (data/phoenix_amulet.py): when a character who owns
it dies, it bursts into flame and they rise from the ashes, a little
wrong. day.py calls cheat_death() after the day's death checks, before
the death is recorded.
"""

import random

import database

from .data.emojis import EMOJI
from .data.forms import FORMS
from .data.phoenix_amulet import DEATH_COMEBACK, PHOENIX_FLAG, PHOENIX_HEALTH
from .data.places import HOME
from .effects import apply_flag_changes
from .mutations import resolve_random_mutations
from .types import Character, Sets


def fits(changes: Sets, character: Character) -> bool:
    """
    Can this comeback happen to the character? Not a form they already
    are, and no new form away from home: places have no cards for a frog.
    """

    form = changes.get("form")
    return form is None or (
        form in FORMS and form != character["form"] and character.get("place", HOME) == HOME
    )


def cheat_death(character: Character) -> str | None:
    """
    If the dead character owns the Phoenix Amulet, bring them back: the
    amulet is used up, health goes to PHOENIX_HEALTH, and a random
    comeback changes them. Returns what happened, for the day's news
    (None if the amulet didn't save them).
    """

    if character["alive"] or PHOENIX_FLAG not in character["flags"]:
        return None

    text, changes = random.choice([c for c in DEATH_COMEBACK if fits(c[1], character)])
    flags = resolve_random_mutations(
        [f"-{PHOENIX_FLAG}", "cheated_death", *changes.get("flags", [])], character
    )

    database.set_character(
        alive=1,
        cause_of_death=None,
        health=PHOENIX_HEALTH,
        flags=apply_flag_changes(character["flags"], flags),
    )

    if "form" in changes:
        database.set_character(form=changes["form"], form_day=character["day"])
        database.set_character(
            flags=apply_flag_changes(database.get_character()["flags"], [f"was_{changes['form']}"])
        )

    return (
        f"{EMOJI.PHOENIX_AMULET} {(character['cause_of_death'] or 'Died').rstrip('.')}... nearly. The Phoenix Amulet bursts into flame, "
        f"and they rise from the ashes {text}."
    )
