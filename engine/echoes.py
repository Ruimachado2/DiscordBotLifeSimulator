"""
Echoes of the past: a card with "echo": "triumph" or "disaster" brings up
a real day of this life by name, with what the channel picked, through
{past_event}, {past_choice} and {past_age} in its text. The rules for which
day are in data/echoes.py. Each day is only brought up once.
"""

import random
from typing import Any

import database
from events import get_event

from .data.echoes import DAYS_TO_ECHO, ECHO_CATEGORIES, ECHO_OUTCOMES
from .types import Character, Event


def echoed_day(event: Event, character: Character) -> dict[str, Any] | None:
    """
    The day of the history this card brings up today, or None if the card
    has no "echo" or no day fits. The same all day long, whatever else is
    played, so the poll and the results always agree.
    """

    kind = event.get("echo")

    if kind is None:
        return None

    days = echo_days(kind, character)

    if not days:
        return None

    # The extreme ones are what people remember.
    extreme = [row for row in days if row["outcome"].startswith("Extreme")]
    return random.Random(f"{character['day']}:{event['id']}").choice(extreme or days)


def echo_days(kind: str, character: Character) -> list[dict[str, Any]]:
    """
    The days an echo card of this kind ("triumph" or "disaster") could
    bring up today. The same for every card of the kind.
    """

    used = {
        link["cause_day"]
        for link in database.get_links()
        if (card := get_event(link["event_id"])) and card.get("echo")
    }
    return [
        row
        for row in database.get_days_by_outcome(
            sorted(ECHO_OUTCOMES[kind]), character["day"] - DAYS_TO_ECHO
        )
        if row["day"] not in used
        and (card := get_event(row["event_id"]))
        and card["category"] in ECHO_CATEGORIES
    ]


def echo_values(event: Event, character: Character) -> dict[str, str]:
    """What {past_event}, {past_choice} and {past_age} become on this card."""

    row = echoed_day(event, character)

    if row is None:
        return {}

    return {
        "past_event": row["event_title"],
        "past_choice": row["chosen_option"],
        "past_age": str(row["age"]),
    }
