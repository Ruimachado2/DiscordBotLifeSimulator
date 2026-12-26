"""
Wants and fears, like the Sims': the character always has one thing
they want and one thing they're afraid of, shown on every poll, so the
community has something to aim for (and to dodge).

    "wish_id": {
        "text": "Wants a pet",               shown to players
        "emoji": "🐶",
        "categories": ["pets_and_animals"],  events that may make it
                                             happen (drawn more often)
        "came_true": ...,   a want: True on the day it comes true
                            a fear: True on the day it comes true (bad!)
        "conquered": ...,   (fears only) True on the day it's faced and
                            beaten: the fear goes for good
        "conditions": {"partner": "single"},  (optional) who can have it
    }

came_true and conquered get the day's report (engine/types.py DayReport) once
the event has been played. succeeded_at() and failed_at() below cover
the usual "a good (or bad) result in these categories", and beat() a
high success, which a fear needs to be conquered.

A want that doesn't come true in DAYS_TO_LET_WANT_GO is let go (a small
disappointment) and a new one comes along; a fear that never comes up
fades after DAYS_TO_FORGET_FEAR. The rewards and penalties are in constants.py
(WANT_GRANTED, FEAR_CAME_TRUE...).
"""

from collections.abc import Callable
from typing import Any, cast

from ..types import DayReport, Wish
from .constants import HIGH_SUCCESS, MILD_FAILURE, MILD_SUCCESS

# Cards in other categories that still count as animal events (Bertha the
# hen, the loft pigeons).
ANIMAL_CHASE_EVENTS = ("chase_egg_hen_1", "chase_egg_hen_2", "home_pigeon_union")


def _is_in(report: DayReport, categories: tuple[str, ...], events: tuple[str, ...]) -> bool:
    """True when the day's event is in one of these categories or is one of these cards."""
    event = report["event"]
    return event.get("category") in categories or event.get("id") in events


def succeeded_at(
    *categories: str, level: int = MILD_SUCCESS, events: tuple[str, ...] = ()
) -> Callable[[DayReport], bool]:
    """
    True when the day's event was in one of these categories (or is one
    of these cards) and went well: any success, or at least the given
    level (beat() below).
    """

    def check(report: DayReport) -> bool:
        result = report["result"]
        return (
            result is not None and _is_in(report, categories, events) and result["level"] >= level
        )

    return check


def beat(*categories: str, events: tuple[str, ...] = ()) -> Callable[[DayReport], bool]:
    """A fear beaten: a high success in one of these categories (or cards)."""

    return succeeded_at(*categories, level=HIGH_SUCCESS, events=events)


def failed_at(*categories: str, events: tuple[str, ...] = ()) -> Callable[[DayReport], bool]:
    """True when the day's event was in one of these categories (or is one of these cards) and went badly."""

    def check(report: DayReport) -> bool:
        result = report["result"]
        return (
            result is not None
            and _is_in(report, categories, events)
            and result["level"] < MILD_FAILURE
        )

    return check


def went_up(field: str) -> Callable[[DayReport], bool]:
    """True when a field of the character (pets, income...) went up with the event."""

    def check(report: DayReport) -> bool:
        character_before = cast(dict[str, Any], report["character_before"])
        character_after_event = cast(dict[str, Any], report["character_after_event"])
        return bool(character_after_event[field] > character_before[field])

    return check


WANTS: dict[str, Wish] = {
    "pet": {
        "text": "Wants a pet",
        "emoji": "🐶",
        "categories": ["pets_and_animals"],
        "came_true": went_up("pets"),
        "conditions": {"pets": {"max": 2}},
    },
    "love": {
        "text": "Wants to fall in love",
        "emoji": "💘",
        "categories": ["relationships", "dating_disasters"],
        "came_true": lambda r: (
            r["character_before"]["partner"] == "single"
            and r["character_after_event"]["partner"] != "single"
        ),
        "conditions": {"partner": "single", "age": {"min": 16}},
    },
    "marriage": {
        "text": "Wants to get married",
        "emoji": "💍",
        "categories": ["relationships"],
        "came_true": lambda r: (
            r["character_after_event"]["partner"] == "married"
            and r["character_before"]["partner"] != "married"
        ),
        "conditions": {"partner": "dating"},
    },
    "baby": {
        "text": "Wants a baby",
        "emoji": "👶",
        "categories": ["relationships"],
        "came_true": went_up("children"),
        "conditions": {"partner": "married", "age": {"max": 50}},
    },
    "fame": {
        "text": "Wants to be internet famous",
        "emoji": "📱",
        "categories": ["internet_fame"],
        "came_true": succeeded_at("internet_fame"),
    },
    "trophy": {
        "text": "Wants to win something",
        "emoji": "🏆",
        "categories": ["sports_and_competitions"],
        "came_true": lambda r: r["result"] is not None and r["result"]["roll"] == 20,
    },
    "fortune": {
        "text": "Wants to strike it rich",
        "emoji": "💰",
        "categories": ["money_madness"],
        "came_true": lambda r: (
            r["character_after_event"]["money"] - r["character_before"]["money"] >= 50
        ),
    },
    "adventure": {
        "text": "Wants an adventure abroad",
        "emoji": "🗺️",
        "categories": ["travel_mishaps"],
        "came_true": succeeded_at("travel_mishaps"),
    },
    "job": {
        "text": "Wants a better job",
        "emoji": "💼",
        "categories": ["work", "weird_jobs"],
        "came_true": went_up("income"),
        "conditions": {"age": {"max": 70}},
    },
    "own_place": {
        "text": "Wants a place of their own",
        "emoji": "🏠",
        "categories": ["home_life"],
        "came_true": lambda r: (
            r["character_before"]["living"] == "parents"
            and r["character_after_event"]["living"] != "parents"
        ),
        "conditions": {"living": "parents"},
    },
    "genius": {
        "text": "Wants to invent something brilliant",
        "emoji": "💡",
        "categories": ["inventions"],
        "came_true": succeeded_at("inventions"),
    },
    "celebrity": {
        "text": "Wants to meet a celebrity",
        "emoji": "🌟",
        "categories": ["celebrity_encounters"],
        "came_true": lambda r: r["event"].get("category") == "celebrity_encounters",
    },
    "good_night_out": {
        "text": "Wants a brilliant night with friends",
        "emoji": "🍷",
        "categories": ["friends"],
        "came_true": succeeded_at("friends"),
    },
    "weird": {
        "text": "Wants something truly strange to happen",
        "emoji": "🛸",
        "categories": ["alien_abduction", "time_travel", "supernatural"],
        "came_true": lambda r: (
            r["event"].get("category")
            in ("alien_abduction", "time_travel", "supernatural", "mutant_spider")
        ),
    },
}

FEARS: dict[str, Wish] = {
    "animals": {
        "text": "Afraid of animals (especially geese)",
        "emoji": "🪿",
        "categories": ["pets_and_animals"],
        # The thing feared is in the house: it weighs on them every night.
        "lives_with": {"goose_lodger": {"stress": 2}},
        "came_true": failed_at("pets_and_animals", events=ANIMAL_CHASE_EVENTS),
        "conquered": beat("pets_and_animals", events=ANIMAL_CHASE_EVENTS),
    },
    "ghosts": {
        "text": "Afraid of ghosts",
        "emoji": "👻",
        "categories": ["supernatural"],
        "came_true": failed_at("supernatural"),
        "conquered": beat("supernatural"),
    },
    "embarrassment": {
        "text": "Terrified of being embarrassed online",
        "emoji": "😳",
        "categories": ["internet_fame"],
        "came_true": failed_at("internet_fame"),
        "conquered": beat("internet_fame"),
    },
    "flying": {
        "text": "Afraid of flying",
        "emoji": "🛫",
        "categories": ["travel_mishaps"],
        "came_true": failed_at("travel_mishaps"),
        "conquered": beat("travel_mishaps"),
    },
    "aliens": {
        "text": "Convinced the aliens are coming",
        "emoji": "👽",
        "categories": ["alien_abduction"],
        "came_true": failed_at("alien_abduction"),
        "conquered": beat("alien_abduction"),
    },
    "the_boss": {
        "text": "Afraid of the boss",
        "emoji": "👔",
        "categories": ["work"],
        "came_true": failed_at("work"),
        "conquered": beat("work"),
        "conditions": {"flags": ["has_job"]},
    },
    "neighbours": {
        "text": "Afraid of the neighbours",
        "emoji": "🏘️",
        "categories": ["neighbours"],
        "came_true": failed_at("neighbours"),
        "conquered": beat("neighbours"),
    },
    "food": {
        "text": "Afraid of trying new food",
        "emoji": "🌶️",
        "categories": ["food_disasters"],
        "came_true": failed_at("food_disasters"),
        "conquered": beat("food_disasters"),
    },
    "poverty": {
        "text": "Afraid of going broke",
        "emoji": "💸",
        "categories": ["money_madness"],
        "came_true": lambda r: (
            r["character_before"]["money"] >= 0 > r["character_after_event"]["money"]
        ),
        "conquered": beat("money_madness"),
    },
    "heartbreak": {
        "text": "Afraid of being dumped",
        "emoji": "💔",
        "categories": ["relationships", "dating_disasters"],
        "came_true": lambda r: (
            r["character_before"]["partner"] != "single"
            and r["character_after_event"]["partner"] == "single"
        ),
        "conquered": beat("relationships"),
        "conditions": {"partner": ["dating", "married"]},
    },
    "hospitals": {
        "text": "Afraid of hospitals",
        "emoji": "🏥",
        "categories": ["sports_and_competitions", "fitness"],
        "came_true": lambda r: (
            r["character_before"]["health"] > 30 >= r["character_after_event"]["health"]
        ),
        "conquered": beat("sports_and_competitions", "fitness", events=("deaths_door",)),
    },
    "family": {
        "text": "Dreads family gatherings",
        "emoji": "👪",
        "categories": ["family_chaos"],
        "came_true": failed_at("family_chaos"),
        "conquered": beat("family_chaos"),
    },
}
