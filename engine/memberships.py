"""
Faction memberships (data/memberships.py): once in a life, a faction the
character stands out with may start its story, which can end with them
belonging to it. The story's cards follow on from each other with "after".
"""

import random

import database

from .data.memberships import AGE_TO_BE_INVITED, MEMBERSHIPS, STORY_STARTED
from .effects import apply_flag_changes
from .options import meets_conditions
from .town_stories import book_story_card
from .types import Character, DayReport


def story_under_way(character: Character) -> bool:
    """Has this life had its faction story, or is one booked?"""

    booked = {event_id for event_id, _ in database.get_scheduled()}
    return STORY_STARTED in character["flags"] or any(
        story["first_card"] in booked for story in MEMBERSHIPS.values()
    )


def drop_lapsed_memberships(character: Character) -> None:
    """End any membership whose "needs_flag" the character no longer has."""

    lapsed = [
        f"-{story['flag']}"
        for story in MEMBERSHIPS.values()
        if "needs_flag" in story
        and story["flag"] in character["flags"]
        and story["needs_flag"] not in character["flags"]
    ]
    if lapsed:
        database.set_character(flags=apply_flag_changes(character["flags"], lapsed))


def update_memberships(report: DayReport, character: Character) -> list[str]:
    """
    On a new day, maybe book the first card of a faction's story. It's a
    surprise, so nothing is added to the day's news.
    Memberships that have lapsed are ended first.
    """

    drop_lapsed_memberships(character)

    if character["age"] < AGE_TO_BE_INVITED or story_under_way(character):
        return []

    stories = list(MEMBERSHIPS.values())
    random.shuffle(stories)

    for story in stories:
        if (
            meets_conditions(story["conditions"], character)
            and random.random() < story["chance_per_day"]
            and book_story_card(story["first_card"], character, 1) is not None
        ):
            break

    return []
