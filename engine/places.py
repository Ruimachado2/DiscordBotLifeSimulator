"""
Places: the character is usually at home, but some cards send them
somewhere else for a while (data/places.py lists the places).

While away:
- only cards for that place are drawn (event_draw.py); home cards, meltdowns,
  the shop and activities wait until they're back
- the place works like a trait (effects.traits_of): its checks change
  rolls and its daily changes happen every day
- abroad, life at home carries on: the home job pays nothing and is
  given away after JOB_WAITS_DAYS, and a partner or children at home
  are missed. A job found abroad ("job_abroad" flag) pays, and is left
  behind on the way home
- where time stands still, nothing at home moves: no ageing, no wages,
  rent or family costs, and follow-ups waiting at home are put back a
  day for every day away

Cards move the character with "sets": {"place": ...}; day.py calls
moved() when the place changes and update_place() at the end of the day.
"""

import database
from events import get_event

from .data.constants import HOMESICK, JOB_WAITS_DAYS
from .data.emojis import EMOJI
from .data.places import HOME, PLACES
from .effects import apply_flag_changes
from .types import Character, Event, Place, Upkeep

JOB_ABROAD = "job_abroad"


def place_of(character: Character) -> Place:
    """Where the character is (home for a character saved before places)."""

    return PLACES[character.get("place", HOME)]


def is_home(character: Character) -> bool:
    return character.get("place", HOME) == HOME


def days_away(character: Character) -> int:
    """Days since the character got where they are (0 on the day they arrive)."""

    return character["day"] - character.get("place_day", 1)


def fits_place(event: Event, character: Character) -> bool:
    """A card only happens in its place ("place", default home)."""

    return event.get("place", HOME) == character.get("place", HOME)


def wages_paid(character: Character) -> bool:
    """Abroad, only a job found there pays."""

    return not place_of(character).get("abroad") or JOB_ABROAD in character["flags"]


def time_passes(character: Character) -> bool:
    """False where time stands still: no ageing and no life at home."""

    return not place_of(character).get("time_stands_still")


def away_upkeep(character: Character) -> list[Upkeep]:
    """Abroad, a partner or children back home are missed every day."""

    if place_of(character).get("abroad") and (
        character["partner"] != "single" or character["children"]
    ):
        return [("Missing everyone at home", dict(HOMESICK))]

    return []


def moved(before: Character, now: Character) -> list[str]:
    """
    The character has just changed place: note the day they arrived,
    leave a job found abroad behind, and say what it means.
    """

    database.set_character(place_day=before["day"])
    news = []
    old, new = PLACES[before.get("place", HOME)], PLACES[now["place"]]

    if old.get("abroad") and JOB_ABROAD in now["flags"]:
        database.set_character(income=0, flags=apply_flag_changes(now["flags"], [f"-{JOB_ABROAD}"]))
        news.append("The job abroad stays abroad: no wages until a new job is found.")

    if new is PLACES[HOME]:
        news.insert(0, f"{old['emoji']} Home at last! Everyday life picks up where it left off.")
        return news

    news.insert(0, f"{new['emoji']} {new['name']}: {new['description']}.")

    if new.get("abroad") and now["income"] and JOB_ABROAD not in now["flags"]:
        news.append(
            "The job at home pays nothing while you're away, "
            f"and it will be given to someone else after {JOB_WAITS_DAYS} days."
        )

    if new.get("abroad") and (now["partner"] != "single" or now["children"]):
        news.append("Everyone at home will be missed: more stress every day you're away.")

    if new.get("time_stands_still"):
        news.append("Back home, time stands still: no ageing, no bills, nobody notices.")

    return news


def update_place(character: Character) -> list[str]:
    """
    The end of a day away: the home job runs out of patience, and where
    time stands still, follow-ups waiting at home are put back a day.
    """

    place = place_of(character)
    news = []

    if (
        place.get("abroad")
        and character["income"]
        and JOB_ABROAD not in character["flags"]
        and days_away(character) >= JOB_WAITS_DAYS
    ):
        database.set_character(income=0)
        news.append(
            f"{EMOJI.JOB} Your job at home has been given to someone else. You're unemployed."
        )

    if place.get("time_stands_still"):
        waiting = {
            event_id
            for event_id, _ in database.get_scheduled()
            if (event := get_event(event_id)) and not fits_place(event, character)
        }
        database.postpone_scheduled(waiting)

    return news
