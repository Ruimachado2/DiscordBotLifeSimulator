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
from .data.mutations import RANDOM_MUTATION
from .data.phoenix_amulet import DEATH_COMEBACK, PHOENIX_FLAG, PHOENIX_HEALTH
from .data.places import HOME
from .effects import apply_flag_changes
from .mutations import mutations_not_owned
from .types import Character, Sets


def fits(changes: Sets, character: Character) -> bool:
    """
    Can this comeback happen to the character? Not a form they already
    are, no new form away from home (places have no cards for a frog),
    and no new mutation for a form that can't mutate or a character who
    has them all.
    """

    if RANDOM_MUTATION in changes.get("flags", []) and not mutations_not_owned(character):
        return False

    form = changes.get("form")
    return form is None or (
        form in FORMS and form != character["form"] and character.get("place", HOME) == HOME
    )


def comeback_flags(changes: Sets, character: Character) -> list[str]:
    """
    The comeback's flags, with "mut_random" swapped for a mutation the
    character doesn't have yet (fits() made sure there is one).
    """

    return [
        random.choice(mutations_not_owned(character)) if flag == RANDOM_MUTATION else flag
        for flag in changes.get("flags", [])
    ]


def cheat_death(character: Character) -> str | None:
    """
    If the dead character owns the Phoenix Amulet, bring them back: the
    amulet is used up, health goes to PHOENIX_HEALTH, and a random
    comeback changes them. Returns what happened, for the day's news
    (None if the amulet didn't save them).
    """

    if character["alive"] or PHOENIX_FLAG not in character["flags"]:
        return None

    comebacks = [c for c in DEATH_COMEBACK if fits(c[1], character)]
    weights = [weight for _, _, weight in comebacks]
    text, changes, _ = random.choices(comebacks, weights=weights)[0]
    amulet_flags = [f"-{PHOENIX_FLAG}", "cheated_death"]
    flags = amulet_flags + comeback_flags(changes, character)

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
