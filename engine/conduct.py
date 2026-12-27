"""
What the character is known for: honest or shifty, kind or selfish. It
comes only from what the channel picks (options marked "conduct"), never
from how the dice fall. Once known for something, they find it easier to
do and people bring it up (events/conduct/). Numbers in data/conduct.py.
"""

import database

from .data.conduct import (
    CONDUCT,
    CONDUCT_MAX,
    CONDUCT_TO_BE_FORGOTTEN,
    CONDUCT_TO_BE_KNOWN,
    IN_CHARACTER_BONUS,
    OUT_OF_CHARACTER_PENALTY,
)
from .data.emojis import EMOJI
from .effects import apply_flag_changes
from .types import Character, Modifier, Option

KNOWN_PREFIX = "known_"


def conduct_modifiers(option: Option, character: Character) -> list[Modifier]:
    """The roll bonus (or penalty) for acting in (or out of) character."""

    mark = option.get("conduct")

    if mark is None:
        return []

    if KNOWN_PREFIX + mark in character["flags"]:
        return [(f"Known to be {CONDUCT[mark]['word']}", IN_CHARACTER_BONUS)]

    opposite = CONDUCT[mark]["opposite"]

    if KNOWN_PREFIX + opposite in character["flags"]:
        return [(f"Known to be {CONDUCT[opposite]['word']}", OUT_OF_CHARACTER_PENALTY)]

    return []


def note_conduct(option: Option, character: Character) -> tuple[list[str], list[str]]:
    """
    Count what was just picked, whatever the roll. Returns what to tell
    the players, and the known_ flags gained and lost.
    """

    mark = option.get("conduct")

    if mark is None:
        return [], []

    rule = CONDUCT[mark]
    scale, step = rule["scale"], rule["step"]
    old = database.get_conduct().get(scale, 0)
    new = max(-CONDUCT_MAX, min(CONDUCT_MAX, old + step))
    database.set_conduct(scale, new)

    flag, opposite = KNOWN_PREFIX + mark, f"{KNOWN_PREFIX}{rule['opposite']}"
    lead = new * step  # how far ahead this kind of choice is
    changes: list[str] = []

    if lead >= CONDUCT_TO_BE_KNOWN and flag not in character["flags"]:
        changes.append(flag)
        news = f"Word's got round: they're known to be **{rule['word']}** now."
    elif opposite in character["flags"] and lead >= -CONDUCT_TO_BE_FORGOTTEN:
        changes.append(f"-{opposite}")
        news = f"People have stopped saying they're {CONDUCT[rule['opposite']]['word']}."
    elif 0 < lead < CONDUCT_TO_BE_KNOWN and flag not in character["flags"]:
        news = f"That was {rule['word']} of them. People notice ({lead} of {CONDUCT_TO_BE_KNOWN})."
    else:
        return [], []

    if changes:
        database.set_character(flags=apply_flag_changes(database.get_character()["flags"], changes))

    return [f"{EMOJI.CONDUCT} {news}"], changes
