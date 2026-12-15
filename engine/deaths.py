"""
The death collection ("losing is fun"): every way a life in this game
has ended, kept across lives like a museum of disasters. Every deadly
option on a card is a way to die waiting to be found, and so are the
deaths of daily life (stress, old age...).
"""

import re

import database
from events import EVENTS

from .data.constants import DEATH_HEALTH, DEATH_OLD_AGE, DEATH_STRESS
from .data.emojis import EMOJI
from .data.forms import FORMS
from .data.mishaps import MISHAPS
from .types import Row

# Deaths by a card that just ran the health out read 'Didn't survive
# "Title" (the community chose: ...)': one-off disasters, not part of
# the collection's count.
ONE_OFF = re.compile(r"^Didn't survive ")


def _all_deaths() -> dict[str, str]:
    """Every known way to die, as {cause: where it comes from}."""

    deaths = {
        DEATH_STRESS: "Daily life",
        DEATH_HEALTH: "Daily life",
        DEATH_OLD_AGE: "Daily life",
    }

    for mishap in MISHAPS:
        deaths[mishap] = "A freak mishap"

    for form in FORMS.values():
        if form.get("worn_out"):
            deaths[form["worn_out"]] = f"Life as a {form['name'].lower()}"

    for event in EVENTS:
        for option in event["options"]:
            if option.get("deadly"):
                deaths[option["deadly"]] = event["title"]

    return deaths


ALL_DEATHS = _all_deaths()


def death_collection() -> dict[str, Row]:
    """
    The game's death collection: {cause: {"times", "first_life",
    "source"}} for every cause found so far, the first found first.
    One-off disasters (a card that ran the health out) are included,
    with source None.
    """

    return {
        cause: {"times": times, "first_life": first, "source": ALL_DEATHS.get(cause)}
        for cause, times, first in database.death_causes()
    }


def collection_count() -> tuple[int, int, int]:
    """(known deaths found, known deaths in all, one-off disasters found)."""

    found = death_collection()
    known = sum(1 for cause in found if cause in ALL_DEATHS)
    one_offs = sum(1 for cause in found if cause not in ALL_DEATHS)

    return known, len(ALL_DEATHS), one_offs


def is_new_death(cause: str | None) -> bool:
    """Has no earlier life in this game died this way?"""

    return bool(cause) and cause not in death_collection()


def previous_death() -> str | None:
    """How the last life before this one ended, if any."""

    last = next(iter(database.get_lives(order="newest", limit=1)), None)
    return last["cause"] if last else None


def death_note(cause: str | None, life: int) -> str:
    """
    What a death adds to the collection, in a line. Call it once the
    life has been recorded.
    """

    found = death_collection().get(cause or "")
    known, total, _ = collection_count()

    if not found:
        return ""

    if found["first_life"] == life:
        where = "a one-off disaster" if found["source"] is None else f"{known} of {total} found"
        return f"{EMOJI.DEATH_NEW} New for the death collection! ({where})"

    times = found["times"]
    suffix = {1: "st", 2: "nd", 3: "rd"}.get(times if times < 20 else times % 10, "th")
    return f"{EMOJI.DEATH_SEEN} A classic: the {times}{suffix} life to go this way"
