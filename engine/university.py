"""
University: getting in always leads to graduation. The night a student
has no graduation booked, one is, so nobody is a student for life.
"""

import database

from .data.constants import GRADUATION_CARD, UNIVERSITY_DAYS
from .stages import stage_of
from .types import Character


def update_university(character: Character) -> tuple[str, int] | None:
    """
    Book a student's graduation if none is waiting, and return
    (card, day). A grown-up who never left is let go the next day.
    """

    if "student" not in character["flags"]:
        return None

    if any(event_id == GRADUATION_CARD for event_id, _ in database.get_scheduled()):
        return None

    young = stage_of(character["age"]).id == "young_adult"
    day = character["day"] + (UNIVERSITY_DAYS if young else 1)
    database.schedule_event(GRADUATION_CARD, day)
    return GRADUATION_CARD, day
