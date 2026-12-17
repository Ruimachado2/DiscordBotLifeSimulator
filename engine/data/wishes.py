"""
Wants and fears, like the Sims': the character always has one thing
they want and one thing they're afraid of, shown on every poll, so the
community has something to aim for (and to dodge).

    "wish_id": {
        "text": "Wants a pet",               shown to players
        "emoji": "🐶",
        "categories": ["pets_and_animals"],  events that may make it
                                             happen (drawn more often)
        "check": ...,       a want: True on the day it comes true
                            a fear: True on the day it comes true (bad!)
        "conquer": ...,     (fears only) True on the day it's faced and
                            beaten: the fear goes for good
        "conditions": {"partner": "single"},  (optional) who can have it
    }

check and conquer get the day's report (engine/types.py DayReport) once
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


def succeeded_at(*categories: str, level: int = MILD_SUCCESS) -> Callable[[DayReport], bool]:
    """
    True when the day's event was in one of these categories and went
    well: any success, or at least the given level (beat() below).
    """

    def check(report: DayReport) -> bool:
        result = report["result"]
        return (
            result is not None
            and report["event"].get("category") in categories
            and result["level"] >= level
        )

    return check


def beat(*categories: str) -> Callable[[DayReport], bool]:
    """A fear beaten: a high success in one of these categories."""

    return succeeded_at(*categories, level=HIGH_SUCCESS)


def failed_at(*categories: str) -> Callable[[DayReport], bool]:
    """True when the day's event was in one of these categories and went badly."""

    def check(report: DayReport) -> bool:
        result = report["result"]
        return (
            result is not None
            and report["event"].get("category") in categories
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
        "check": went_up("pets"),
        "conditions": {"pets": {"max": 2}},
    },
    "love": {
        "text": "Wants to fall in love",
        "emoji": "💘",
        "categories": ["relationships", "dating_disasters"],
        "check": lambda r: (
            r["character_before"]["partner"] == "single"
            and r["character_after_event"]["partner"] != "single"
        ),
        "conditions": {"partner": "single", "age": {"min": 16}},
    },
    "marriage": {
        "text": "Wants to get married",
        "emoji": "💍",
        "categories": ["relationships"],
        "check": lambda r: (
            r["character_after_event"]["partner"] == "married"
            and r["character_before"]["partner"] != "married"
        ),
        "conditions": {"partner": "dating"},
    },
    "baby": {
        "text": "Wants a baby",
        "emoji": "👶",
        "categories": ["relationships"],
        "check": went_up("children"),
        "conditions": {"partner": "married", "age": {"max": 50}},
    },
    "fame": {
        "text": "Wants to be internet famous",
        "emoji": "📱",
        "categories": ["internet_fame"],
        "check": succeeded_at("internet_fame"),
    },
    "trophy": {
        "text": "Wants to win something",
        "emoji": "🏆",
        "categories": ["sports_and_competitions"],
        "check": lambda r: r["result"] is not None and r["result"]["roll"] == 20,
    },
    "fortune": {
        "text": "Wants to strike it rich",
        "emoji": "💰",
        "categories": ["money_madness"],
        "check": lambda r: (
            r["character_after_event"]["money"] - r["character_before"]["money"] >= 50
        ),
    },
    "adventure": {
        "text": "Wants an adventure abroad",
        "emoji": "✈️",
        "categories": ["travel_mishaps"],
        "check": succeeded_at("travel_mishaps"),
    },
    "job": {
        "text": "Wants a better job",
        "emoji": "💼",
        "categories": ["work", "weird_jobs"],
        "check": went_up("income"),
        "conditions": {"age": {"max": 70}},
    },
    "own_place": {
        "text": "Wants a place of their own",
        "emoji": "🏠",
        "categories": ["home_life"],
        "check": lambda r: (
            r["character_before"]["living"] == "parents"
            and r["character_after_event"]["living"] != "parents"
        ),
        "conditions": {"living": "parents"},
    },
    "genius": {
        "text": "Wants to invent something brilliant",
        "emoji": "💡",
        "categories": ["inventions"],
        "check": succeeded_at("inventions"),
    },
    "celebrity": {
        "text": "Wants to meet a celebrity",
        "emoji": "🌟",
        "categories": ["celebrity_encounters"],
        "check": lambda r: r["event"].get("category") == "celebrity_encounters",
    },
    "good_night_out": {
        "text": "Wants a brilliant night with friends",
        "emoji": "🎉",
        "categories": ["friends"],
        "check": succeeded_at("friends"),
    },
    "weird": {
        "text": "Wants something truly strange to happen",
        "emoji": "🛸",
        "categories": ["alien_abduction", "time_travel", "supernatural"],
        "check": lambda r: (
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
        "check": failed_at("pets_and_animals"),
        "conquer": beat("pets_and_animals"),
    },
    "ghosts": {
        "text": "Afraid of ghosts",
        "emoji": "👻",
        "categories": ["supernatural"],
        "check": failed_at("supernatural"),
        "conquer": beat("supernatural"),
    },
    "embarrassment": {
        "text": "Terrified of being embarrassed online",
        "emoji": "😳",
        "categories": ["internet_fame"],
        "check": failed_at("internet_fame"),
        "conquer": beat("internet_fame"),
    },
    "flying": {
        "text": "Afraid of flying",
        "emoji": "🛫",
        "categories": ["travel_mishaps"],
        "check": failed_at("travel_mishaps"),
        "conquer": beat("travel_mishaps"),
    },
    "aliens": {
        "text": "Convinced the aliens are coming",
        "emoji": "👽",
        "categories": ["alien_abduction"],
        "check": failed_at("alien_abduction"),
        "conquer": beat("alien_abduction"),
    },
    "the_boss": {
        "text": "Afraid of the boss",
        "emoji": "👔",
        "categories": ["work"],
        "check": failed_at("work"),
        "conquer": beat("work"),
        "conditions": {"income": {"min": 1}},
    },
    "neighbours": {
        "text": "Afraid of the neighbours",
        "emoji": "🏡",
        "categories": ["neighbours"],
        "check": failed_at("neighbours"),
        "conquer": beat("neighbours"),
    },
    "food": {
        "text": "Afraid of trying new food",
        "emoji": "🌶️",
        "categories": ["food_disasters"],
        "check": failed_at("food_disasters"),
        "conquer": beat("food_disasters"),
    },
    "poverty": {
        "text": "Afraid of going broke",
        "emoji": "💸",
        "categories": ["money_madness"],
        "check": lambda r: (
            r["character_before"]["money"] >= 0 > r["character_after_event"]["money"]
        ),
        "conquer": beat("money_madness"),
    },
    "heartbreak": {
        "text": "Afraid of being dumped",
        "emoji": "💔",
        "categories": ["relationships", "dating_disasters"],
        "check": lambda r: (
            r["character_before"]["partner"] != "single"
            and r["character_after_event"]["partner"] == "single"
        ),
        "conquer": beat("relationships"),
        "conditions": {"partner": ["dating", "married"]},
    },
    "hospitals": {
        "text": "Afraid of hospitals",
        "emoji": "🏥",
        "categories": ["sports_and_competitions", "fitness"],
        "check": lambda r: (
            r["character_before"]["health"] > 30 >= r["character_after_event"]["health"]
        ),
        "conquer": beat("sports_and_competitions", "fitness"),
    },
    "family": {
        "text": "Dreads family gatherings",
        "emoji": "🦃",
        "categories": ["family_chaos"],
        "check": failed_at("family_chaos"),
        "conquer": beat("family_chaos"),
    },
}
