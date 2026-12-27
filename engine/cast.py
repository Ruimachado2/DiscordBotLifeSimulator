"""
The recurring cast (data/cast.py): a rival, a nosy neighbour, a mentor,
an ex, a man in a bunny suit and a cursed porcelain clown who keep
coming back. Each has a name, an opinion of the
character (-5 to 5) and whether they have met. Cards meet them, change
their opinion and test it; the opinion helps or hurts rolls on cards
that feature them.
"""

import json
import random
from typing import Any

import database
from events import EVENTS

from .conditional_stats import has_job
from .data.cast import (
    CAST,
    EX_FLAGS,
    EX_STARTING_OPINION,
    FROGGED,
    GONE,
    MET,
    NOT_MET,
    OPINION_MAX,
    OPINION_MIN,
    OPINION_TO_GET_ROLL_POINT,
    OPINION_WORDS,
)
from .data.constants import PLACEHOLDER_PATTERN, TEXT_FIELDS
from .data.names import PEOPLE_NAMES
from .types import Character, Event, Modifier, Option


def featured_cast(event: Event) -> set[str]:
    """The cast members a card mentions anywhere in its text."""

    texts = [event["title"], event["description"]]
    texts += [str(option.get(field, "")) for option in event["options"] for field in TEXT_FIELDS]

    return {name for text in texts for name in PLACEHOLDER_PATTERN.findall(text) if name in CAST}


# Which cast members each card features, by event id.
FEATURED: dict[str, set[str]] = {event["id"]: featured_cast(event) for event in EVENTS}


def cast_of() -> dict[str, dict[str, Any]]:
    """Everyone in the cast: {role: {"name", "opinion", "met"}}."""

    return database.get_cast()


def opinion_word(opinion: int) -> str:
    """How someone feels, in words ("holds a grudge")."""

    word = OPINION_WORDS[0][1]

    for limit, text in OPINION_WORDS:
        if opinion >= limit:
            word = text

    return word


def sync_cast(names_before: dict[str, Any] | None = None) -> None:
    """
    Give every cast role a name: their fixed one (also for lives that
    started under another name), or a random one for the rival and the
    ex. When a partner has just left (names_before still has them and
    the character is single now), they become the ex.
    """

    character = database.get_character()
    cast = database.get_cast()
    taken = {person["name"] for person in cast.values()}

    for role, info in CAST.items():
        person = cast.get(role)
        fixed = info.get("name")

        if person is None:
            name = fixed or random.choice([n for n in PEOPLE_NAMES if n not in taken])
            taken.add(name)
            database.save_person(role, name, 0, NOT_MET)
        elif fixed and person["name"] != fixed:
            database.save_person(role, fixed, person["opinion"], person["met"])

    # The boss goes with the job: the next one is somebody new.
    boss = database.get_cast()["boss"]

    if boss["met"] != NOT_MET and not has_job(character):
        others = [n for n in PEOPLE_NAMES if n not in taken]
        database.save_person("boss", random.choice(others), 0, NOT_MET)

    partner = (names_before or {}).get("partner")

    if partner and character["partner"] == "single":
        database.save_person("ex", partner, EX_STARTING_OPINION, MET)
        flags = [f for f in character["flags"] if f not in EX_FLAGS]
        if flags != character["flags"]:
            database.set_character(flags=flags)


def cast_names() -> dict[str, str]:
    """The cast's names, for {rival}, {neighbour}... in card text."""

    return {role: person["name"] for role, person in database.get_cast().items()}


def cast_problems(rule: Any) -> list[str]:
    """Why a "cast" condition isn't met (empty if it is)."""

    cast = database.get_cast()
    reasons = []

    for role, need in rule.items():
        person = cast.get(role, {"met": NOT_MET, "opinion": 0})

        if need == "unmet":
            if person["met"] != NOT_MET:
                reasons.append(f"already met the {role}")
        elif person["met"] != MET:
            reasons.append(f"hasn't met the {role}")
        elif isinstance(need, dict):
            if person["opinion"] < need.get("min", OPINION_MIN):
                reasons.append(f"{role} opinion {person['opinion']} < {need['min']}")
            if person["opinion"] > need.get("max", OPINION_MAX):
                reasons.append(f"{role} opinion {person['opinion']} > {need['max']}")

    return reasons


def apply_cast_changes(changes: dict[str, Any]) -> list[tuple[str, int | None, int | None]]:
    """
    Change how the cast feels: {"rival": "+1"} (meets them first if
    needed), {"rival": "gone"}, {"rival": "frog"} (gone, as a frog),
    or {"rival": "friend"} (they leave the
    cast and become the best friend, with the best_friend flag). Returns (role, opinion before, opinion
    after), None meaning not met yet (before) or gone (after).
    """

    cast = database.get_cast()
    happened: list[tuple[str, int | None, int | None]] = []

    for role, change in changes.items():
        person = cast.get(role)

        if person is None or person["met"] in (GONE, FROGGED):
            continue

        old = person["opinion"] if person["met"] == MET else None

        if change in ("gone", "friend", "frog"):
            state = FROGGED if change == "frog" else GONE
            database.save_person(role, person["name"], person["opinion"], state)
            happened.append((role, old, None))

            # They become the best friend (the card also gives the
            # best_friend flag), keeping their name.
            if change == "friend":
                names = json.loads(database.get_character()["cast_names"] or "{}")
                names["friend"] = person["name"]
                database.set_character(cast_names=json.dumps(names))

            continue

        new = max(OPINION_MIN, min(OPINION_MAX, (old or 0) + int(change)))
        database.save_person(role, person["name"], new, MET)

        if new != old:
            happened.append((role, old, new))

    return happened


def opinion_modifiers(option: Option, character: Character) -> list[Modifier]:
    """
    Roll bonuses from the cast a card features: someone who likes the
    character helps, someone with a grudge gets in the way.
    """

    roles = FEATURED.get(option.get("event_id", ""), set())

    if not roles:
        return []

    cast = database.get_cast()
    modifiers: list[Modifier] = []

    for role in sorted(roles):
        person = cast.get(role)

        if person and person["met"] == MET:
            amount = int(person["opinion"] / OPINION_TO_GET_ROLL_POINT)

            if amount:
                modifiers.append((f"{person['name']} ({opinion_word(person['opinion'])})", amount))

    return modifiers


def cast_change_text(role: str, old: int | None, new: int | None) -> str:
    """A cast change in a line: met, warming up, cooling off or gone."""

    person = database.get_cast().get(role, {"name": role})
    info = CAST[role]
    who = f"{info['emoji']} {person['name']} ({info['title']})"

    if new is None:
        if person.get("met") == FROGGED:
            return f"{who} is now a frog"

        friend = json.loads(database.get_character()["cast_names"] or "{}").get("friend")

        if friend == person["name"]:
            return f"{who} is now your best friend"

        return f"{who} is gone from your life"
    if old is None:
        return f"{who} has entered your life: {opinion_word(new)}"

    trend = "likes you more" if new > old else "likes you less"
    return f"{who} {trend}: {opinion_word(new)} ({new:+d})"


def cast_text() -> str:
    """Everyone the character knows, in a line each."""

    lines = []

    for role, person in database.get_cast().items():
        if person["met"] == MET and role in CAST:
            info = CAST[role]
            lines.append(
                f"{info['emoji']} {person['name']}, {info['title']}: "
                f"{opinion_word(person['opinion'])} ({person['opinion']:+d})"
            )

    return "\n".join(lines)
