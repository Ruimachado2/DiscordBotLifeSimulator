"""
Places: the character is usually at home, but some cards send them
somewhere else for a while (data/places.py lists the places).

While away:
- only cards for that place are drawn (event_draw.py); home cards, meltdowns,
  the shop and activities wait until they're back
- the place works like a trait (effects.traits_of): its checks change
  rolls and its daily changes happen every day
- abroad, life at home carries on: the home job pays nothing and is
  given away after DAYS_AWAY_TO_LOSE_JOB, and a partner or children at home
  are missed. A job found abroad ("job_abroad" flag) pays, and is left
  behind on the way home
- where time stands still, nothing at home moves: no ageing, no wages,
  rent or family costs, and follow-ups waiting at home are put back a
  day for every day away

Cards move the character with "sets": {"place": ...}; day.py calls
moved() when the place changes and update_place() at the end of the day.
"""

import database
from events import EVENTS, get_event

from .conditional_stats import has_job
from .data.constants import DAYS_AWAY_TO_LOSE_JOB, HOMESICK_PER_DAY, JOB_FLAG
from .data.emojis import EMOJI
from .data.experiences import EXPERIENCES
from .data.forms import FORMS
from .data.places import HOME, PLACES, RETURN_VISIT_FLAG, WARDROBE_FLAG
from .effects import apply_flag_changes
from .types import Character, Event, Place, Upkeep

JOB_ABROAD = "job_abroad"


def place_of(character: Character) -> Place:
    """Where the character is (home for a character saved before places)."""

    return PLACES[character.get("place", HOME)]


def wilting(character: Character) -> dict[str, dict[str, int]]:
    """The flags that can't cope where the character is, with what each costs a day."""

    flags = character.get("flags", [])
    return {
        flag: cost for flag, cost in place_of(character).get("wilts", {}).items() if flag in flags
    }


def is_home(character: Character) -> bool:
    return character.get("place", HOME) == HOME


def days_away(character: Character) -> int:
    """Days since the character got where they are (0 on the day they arrive)."""

    return character["day"] - character.get("place_day", 1)


def fits_place(event: Event, character: Character) -> bool:
    """A card only happens in its place ("place", default home)."""

    return event.get("place", HOME) == character.get("place", HOME)


def send_home_if_stranded(character: Character) -> list[str]:
    """
    A form that only has its own cards (a frog) may find none where it
    is: whoever it happens to is sent home, or no day could happen.
    """

    form = character.get("form", "human")

    if is_home(character) or not FORMS[form].get("own_events_only"):
        return []

    if any(fits_place(event, character) and form in event.get("forms", []) for event in EVENTS):
        return []

    database.set_character(place=HOME)
    news = f"{EMOJI.POSTED_HOME} Someone puts you in a shoebox with air holes and posts you home."
    return [news, *moved(character, database.get_character())]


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
        return [("Missing everyone at home", dict(HOMESICK_PER_DAY))]

    return []


def moved(character_before: Character, character_now: Character) -> list[str]:
    """
    The character has just changed place: note the day they arrived,
    leave a job found abroad behind, and say what it means.
    """

    database.set_character(place_day=character_before["day"])
    news = []
    _remember_place(character_before, character_now)
    old, new = PLACES[character_before.get("place", HOME)], PLACES[character_now["place"]]

    if old.get("abroad") and JOB_ABROAD in character_now["flags"]:
        database.set_character(
            income=0,
            flags=apply_flag_changes(character_now["flags"], [f"-{JOB_ABROAD}", f"-{JOB_FLAG}"]),
        )
        news.append("The job abroad stays abroad: no wages until a new job is found.")

    if new is PLACES[HOME]:
        news.insert(0, f"{old['emoji']} Home at last! Everyday life picks up where it left off.")
        return news

    news.insert(0, f"{new['emoji']} {new['name']}: {new['description']}.")

    if new.get("abroad") and has_job(character_now) and JOB_ABROAD not in character_now["flags"]:
        news.append(
            "The job at home pays nothing while you're away, "
            f"and it will be given to someone else after {DAYS_AWAY_TO_LOSE_JOB} days."
        )

    if new.get("abroad") and (character_now["partner"] != "single" or character_now["children"]):
        news.append("Everyone at home will be missed: more stress every day you're away.")

    if new.get("time_stands_still"):
        news.append("Back home, time stands still: no ageing, no bills, nobody notices.")

    return news


def _remember_place(character_before: Character, character_now: Character) -> None:
    """
    A first arrival records that they know the way back (offered by
    /activity, events/activities/trips.py); going home ends the visit.
    """

    place = character_now["place"]
    flags = character_now["flags"]

    if place == HOME:
        flags = apply_flag_changes(flags, [f"-{RETURN_VISIT_FLAG}"])
    else:
        known = f"been_{place}"

        if known in EXPERIENCES and known not in database.get_experiences():
            database.add_experience(known, character_before["day"])

        if place == "lintwold":
            flags = apply_flag_changes(flags, [WARDROBE_FLAG])

    if flags != character_now["flags"]:
        database.set_character(flags=flags)


def update_place(character: Character) -> list[str]:
    """
    The end of a day away: the home job runs out of patience, and where
    time stands still, follow-ups waiting at home are put back a day.
    """

    place = place_of(character)
    news = []

    if (
        place.get("abroad")
        and has_job(character)
        and JOB_ABROAD not in character["flags"]
        and days_away(character) >= DAYS_AWAY_TO_LOSE_JOB
    ):
        database.set_character(
            income=0, flags=apply_flag_changes(character["flags"], [f"-{JOB_FLAG}"])
        )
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
