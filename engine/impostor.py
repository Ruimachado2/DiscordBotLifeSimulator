"""
The impostor (events/impostor/): somebody in town has been swapped for an
alien. For a while the daily results mention people's odd moments: one
for everybody, two for whoever was swapped. Then the channel names them.
"""

import random

from .data.cast import CAST
from .data.emojis import EMOJI
from .data.town_stories import (
    IMPOSTOR_ABOUT,
    IMPOSTOR_CONFRONTATION,
    IMPOSTOR_RULE,
    SLIP_CHANCE,
    SLIP_COUNT_PREFIX,
    SLIPS,
)
from .effects import change_flags
from .places import is_home
from .town_stories import book_story_card, hidden_answer, story_draw
from .types import Character, DayReport


def slips_in_order(character: Character) -> list[tuple[str, str]]:
    """Every slip this life will show, as (who, what), in order."""

    draw = story_draw(character, "impostor:slips")
    swapped = hidden_answer("impostor", character)
    slips = [
        (role, slip)
        for role, lines in SLIPS.items()
        for slip in draw.sample(lines, 2 if role == swapped else 1)
    ]
    draw.shuffle(slips)
    return slips


def slips_seen(character: Character) -> int:
    return next(
        (
            int(flag.removeprefix(SLIP_COUNT_PREFIX))
            for flag in character["flags"]
            if flag.startswith(SLIP_COUNT_PREFIX)
        ),
        0,
    )


def update_impostor(report: DayReport, character: Character) -> list[str]:
    """Show the next slip now and then, and book the confrontation after the last."""

    if (
        report["event"]["category"] == "impostor"
        and IMPOSTOR_ABOUT in (report["character_before"]["flags"])
    ):
        return [f"{EMOJI.CASE_FILE} {impostor_ending(character)}"] if report["result"] else []

    if IMPOSTOR_ABOUT not in character["flags"] or not is_home(character):
        return []

    slips, seen = slips_in_order(character), slips_seen(character)

    if seen >= len(slips):
        book_story_card(IMPOSTOR_CONFRONTATION, character, in_days=1)
        return []

    if random.random() >= SLIP_CHANCE:
        return []

    change_flags(f"-{SLIP_COUNT_PREFIX}{seen}", f"{SLIP_COUNT_PREFIX}{seen + 1}")
    return [f"{EMOJI.ODD_MOMENT} {slips[seen][1]}"]


def impostor_ending(character: Character) -> str:
    name = CAST[hidden_answer("impostor", character)]["name"]
    return (
        f"It was **{name}** who'd been swapped. The real one is back from a week by a very "
        "distant sea, with a tan and no questions."
    )


def impostor_text(character: Character) -> str | None:
    """The reminder in the case file (None when nobody has been swapped)."""

    if IMPOSTOR_ABOUT not in character["flags"]:
        return None

    people = ", ".join(f"{CAST[role]['emoji']} {CAST[role]['name']}" for role in SLIPS)
    left = len(slips_in_order(character)) - slips_seen(character)
    return (
        f"**The Impostor**: somebody in town isn't themselves.\n{IMPOSTOR_RULE}\n"
        f"It's one of these: {people}.\nOdd moments still to come: {left}"
    )
