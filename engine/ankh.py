"""
The Ankh (data/ankh.py): when a character who owns it dies, it
crumbles and brings them back, a little wrong. day.py calls
cheat_death() after the day's death checks, before the death is
recorded.
"""

import random

import database

from .data.ankh import ANKH_FLAG, ANKH_HEALTH, COMEBACKS
from .data.emojis import EMOJI
from .data.forms import FORMS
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
    If the dead character owns the Ankh, bring them back: the Ankh is
    used up, health goes to ANKH_HEALTH, and a random comeback changes
    them. Returns what happened, for the day's news (None if the Ankh
    didn't save them).
    """

    if character["alive"] or ANKH_FLAG not in character["flags"]:
        return None

    text, changes = random.choice([c for c in COMEBACKS if fits(c[1], character)])
    flags = resolve_random_mutations(
        [f"-{ANKH_FLAG}", "cheated_death", *changes.get("flags", [])], character
    )

    database.set_character(
        alive=1,
        cause_of_death=None,
        health=ANKH_HEALTH,
        flags=apply_flag_changes(character["flags"], flags),
    )

    if "form" in changes:
        database.set_character(form=changes["form"], form_day=character["day"])
        database.set_character(
            flags=apply_flag_changes(database.get_character()["flags"], [f"was_{changes['form']}"])
        )

    return (
        f"{EMOJI.ANKH} {(character['cause_of_death'] or 'Died').rstrip('.')}... nearly. The Ankh crumbles to dust, "
        f"and they come back {text}."
    )
