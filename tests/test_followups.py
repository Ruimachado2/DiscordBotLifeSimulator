"""Everyday sequels step aside for other booked events."""

import database
import engine
from engine.event_draw import due_followup
from events import EVENTS


def test_a_story_card_goes_before_a_waiting_sequel(character):
    free = [e for e in EVENTS if e.get("followup_only") and not e.get("conditions")]
    sequel = next(e for e in free if e.get("can_wait") and e.get("stages") is None)
    story = next(
        e
        for e in free
        if not e.get("can_wait") and engine.event_draw.can_happen(e, character, set())
    )
    day = character["day"]

    assert due_followup(character, set(), [(sequel["id"], day), (story["id"], day)]) is story
    assert due_followup(character, set(), [(sequel["id"], day)]) is sequel


def test_everyday_sequels_dont_reset_the_quiet_days(character):
    sequel = next(e for e in EVENTS if e.get("can_wait"))
    database.set_character(day=20)
    database.add_link(19, sequel["id"], sequel["title"], 12, "Before", "That")

    assert engine.quiet_days(database.get_character()) == 19

    database.add_link(18, "another_card", "Another", 12, "Before", "That")

    assert engine.quiet_days(database.get_character()) == 2
