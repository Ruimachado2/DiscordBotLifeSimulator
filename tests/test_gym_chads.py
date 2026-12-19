"""
The Gym Chads: kind bodybuilders only gym members meet. Their cards need
the membership, and each one stays inside the card format's rules.
"""

import database
import engine
import events
from engine.data.factions import STANDING_TO_BE_FRIENDLY, STANDING_TO_BE_HOSTILE
from engine.types import Character

GYM_FLAG = "item_gym"


def gym_chad_cards() -> list[engine.Event]:
    return [event for event in events.EVENTS if event["category"] == "gym_chads"]


def drawable(character: Character) -> list[str]:
    """The gym chad cards that could be the day's event for this character."""

    return [event["id"] for event in gym_chad_cards() if engine.can_happen(event, character, set())]


def test_the_gym_chads_are_a_faction() -> None:
    assert "gym_chads" in engine.FACTIONS
    assert gym_chad_cards()


def test_only_gym_members_meet_the_chads(character: Character) -> None:
    assert drawable(character) == []

    database.set_character(flags=[GYM_FLAG])

    assert drawable(database.get_character())


def test_friendly_visits_need_standing_and_trouble_needs_dislike(character: Character) -> None:
    database.set_character(flags=[GYM_FLAG])
    member = database.get_character()

    assert "gym_chads_birthday_cake" not in drawable(member)
    assert "gym_chads_gentle_disappointment" not in drawable(member)

    database.set_reputation("gym_chads", STANDING_TO_BE_FRIENDLY)
    assert "gym_chads_birthday_cake" in drawable(member)

    database.set_reputation("gym_chads", STANDING_TO_BE_HOSTILE)
    assert "gym_chads_gentle_disappointment" in drawable(member)
    assert "gym_chads_birthday_cake" not in drawable(member)


def test_a_chad_card_moves_their_standing() -> None:
    card = next(event for event in gym_chad_cards() if event["id"] == "gym_chads_spotter")

    assert engine.faction_of(card) == "gym_chads"
