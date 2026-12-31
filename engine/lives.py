"""
Whole lives: the summary of a life, achievements, score, epitaphs,
what the next life inherits, and starting a new one.
"""

import random
from collections import Counter
from datetime import datetime
from typing import Any

import database
from events import EVENTS

from .cast import sync_cast
from .data import epitaphs
from .data.achievements import ACHIEVEMENTS, HINTS, PROGRESS
from .data.constants import (
    HEIRLOOMS,
    INHERITANCE_MAX,
    INHERITANCE_SHARE,
    MONEY_TO_GET_SCORE_POINT,
    SCORE_PER_ACHIEVEMENT,
    SCORE_PER_DAY,
    SPIRAL_WINDOW_DAYS,
    STARTING_MONEY,
    VOTERS_TO_GET_UNANIMOUS_BONUS,
)
from .deaths import is_new_death, previous_death
from .factions import reputation
from .helpers import stat_value
from .meltdowns import is_meltdown
from .names import fill_text, name_values, sync_names
from .personality import personality_text, roll_personality
from .types import Character, Legacy, LifeRecord
from .wishes import refresh_wishes

# The cards never change after loading, so these are worked out once.
_CATEGORY_OF = {event["id"]: event["category"] for event in EVENTS}
_MELTDOWNS = frozenset(event["id"] for event in EVENTS if is_meltdown(event["id"]))


def _most_in_five(dice: list[int], number: int) -> int:
    """The most times this number came up in any five rolls running."""

    found = [i for i, die in enumerate(dice) if die == number]
    best = first = 0

    for last, place in enumerate(found):
        while place - found[first] >= 5:
            first += 1
        best = max(best, last - first + 1)

    return best


def epitaph_options(character: Character, life: LifeRecord) -> list[str]:
    """
    The epitaphs the community chooses between when a life ends: up to
    two that fit this life, the rest from the ones that fit anyone.
    """

    draw = random.Random(f"{character.get('fate_seed', 0)}:epitaph")
    fitting = [text for test, text in epitaphs.EPITAPHS if test(character, life)]
    draw.shuffle(fitting)
    generic = list(epitaphs.GENERIC_EPITAPHS)
    draw.shuffle(generic)

    picked = fitting[: epitaphs.EPITAPH_CHOICES - 1]
    picked += [t for t in generic if t not in picked][: epitaphs.EPITAPH_CHOICES - len(picked)]

    values = {
        **name_values(character),
        "age": character["age"],
        "children": character["children"],
        "pets": character["pets"],
    }

    return [fill_text(text, values) for text in picked]


def life_summary(character: Character, died: bool) -> dict[str, Any]:
    """What achievements are checked against (see data/achievements.py)."""

    # Worked out every night from the whole life, so it has to be quick.
    history = database.get_life_decisions()
    categories: Counter[str] = Counter(
        _CATEGORY_OF[event_id] for _, event_id, *_ in history if event_id in _CATEGORY_OF
    )
    young_categories: Counter[str] = Counter(
        _CATEGORY_OF[event_id]
        for _, event_id, age, *_ in history
        if age is not None and age < 25 and event_id in _CATEGORY_OF
    )
    unanimous = unanimous_run = run = 0

    for _, _, _, votes, voters, _, _ in history:
        if (voters or 0) >= VOTERS_TO_GET_UNANIMOUS_BONUS and votes == voters:
            unanimous += 1
            run += 1
            unanimous_run = max(unanimous_run, run)
        else:
            run = 0

    dice = [row[5] for row in history]

    # Meltdowns, and the most of them within SPIRAL_WINDOW_DAYS.
    meltdown_days = [day for day, event_id, *_ in history if event_id in _MELTDOWNS]
    spiral = max(
        (
            sum(1 for d in meltdown_days if day <= d < day + SPIRAL_WINDOW_DAYS)
            for day in meltdown_days
        ),
        default=0,
    )

    return {
        "character": character,
        "died": died,
        "days": character["day"],
        "natural_20s": dice.count(20),
        "natural_1s": dice.count(1),
        "unanimous": unanimous,
        "fate": sum(1 for row in history if row[6]),
        "categories": categories,
        "young_categories": young_categories,
        "all_categories": len({event["category"] for event in EVENTS}),
        "hot_streak": _most_in_five(dice, 20),
        "cold_streak": _most_in_five(dice, 1),
        "unanimous_run": unanimous_run,
        "reputation": reputation(),
        "new_death": died
        and bool(database.get_lives(limit=1))
        and is_new_death(character["cause_of_death"]),
        "same_death": died and character["cause_of_death"] == previous_death(),
        "meltdowns": len(meltdown_days),
        "meltdown_spiral": spiral,
        "wishes": database.wish_outcomes(),
    }


def check_achievements(character: Character, died: bool) -> list[dict[str, Any]]:
    """Unlock and return the achievements newly earned today."""

    unlocked = set(database.get_unlocked())
    life = life_summary(character, died)
    new = []

    for achievement in ACHIEVEMENTS:
        if achievement["id"] not in unlocked and achievement["check"](life):
            database.unlock(achievement["id"], character["day"])
            new.append(achievement)

    return new


def achievement_progress(character: Character) -> list[dict[str, Any]]:
    """
    The achievements this life hasn't earned yet, closest first, each
    with "now" and "goal" when there's a number to count towards and a
    "hint" when there's one (data/achievements.py PROGRESS and HINTS).
    """

    unlocked = set(database.get_unlocked())
    life = life_summary(character, died=False)
    locked = []

    for achievement in ACHIEVEMENTS:
        if achievement["id"] in unlocked:
            continue

        entry = dict(achievement)
        counter = PROGRESS.get(achievement["id"])

        if counter:
            entry["now"], entry["goal"] = counter(life)
        if achievement["id"] in HINTS:
            entry["hint"] = HINTS[achievement["id"]]

        locked.append(entry)

    def closeness(entry: dict[str, Any]) -> float:
        if "goal" not in entry:
            return -1
        return max(0, entry["now"]) / entry["goal"]

    return sorted(locked, key=closeness, reverse=True)


def life_score(character: Character, achievements: list[str]) -> int:
    return (
        character["day"] * SCORE_PER_DAY
        + len(achievements) * SCORE_PER_ACHIEVEMENT
        + max(0, character["money"]) // MONEY_TO_GET_SCORE_POINT
    )


def heirloom_for(character: Character) -> str:
    """The heirloom flag the next character gets from this one."""

    best = max(HEIRLOOMS, key=lambda stat: stat_value(character, stat))
    return HEIRLOOMS[best]


def inheritance_for(character: Character) -> int:
    return min(INHERITANCE_MAX, int(max(0, character["money"]) * INHERITANCE_SHARE))


def record_life(character: Character) -> LifeRecord:
    """Add the life that just ended to the hall of past lives."""

    achievements = database.get_unlocked()
    life: LifeRecord = {
        "life": character["life"],
        "age": character["age"],
        "days": character["day"],
        "cause": character["cause_of_death"],
        "score": life_score(character, achievements),
        "achievements": achievements,
        "heirloom": heirloom_for(character),
        "inheritance": inheritance_for(character),
        "ended": datetime.now().strftime("%Y-%m-%d"),
        "name": character["life_name"],
        "image": character["life_image"],
        "personality": personality_text(character),
    }

    database.record_life(**life)

    return life


def life_name(character: Character) -> str:
    """The name the admin gave this life, or "Life #3"."""

    return character.get("life_name") or f"Life #{character['life']}"


def new_life(inherit: bool = True) -> Legacy | None:
    """
    Start a new character. If the previous character died (and their
    life was recorded), the new one inherits their heirloom and a share
    of their money, unless inherit is False (simulations use that so
    every life is independent and can be replayed on its own).

    Returns the legacy received as {"from_life", "heirloom",
    "inheritance"}, or None.
    """

    previous = database.get_character()
    last = next(iter(database.get_lives(order="newest", limit=1)), None)

    database.reset_game()
    database.set_character(
        life=(last["id"] + 1) if last else 1,
        fate_seed=random.randrange(1_000_000_000),
        personality=roll_personality(),
    )
    sync_cast()
    sync_names()
    refresh_wishes()

    if not (inherit and last and not previous["alive"] and previous["life"] == last["id"]):
        return None

    database.set_character(
        flags=[last["heirloom"]],
        money=STARTING_MONEY + last["inheritance"],
    )

    return {
        "from_life": last["id"],
        "heirloom": last["heirloom"],
        "inheritance": last["inheritance"],
    }
