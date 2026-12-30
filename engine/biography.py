"""
A written life story, told when the character dies: a few short
paragraphs made from what really happened, for the channel to keep.

The same life is always told the same way (the phrases are picked with
the life's fate seed).
"""

import random

import database

from .consequences import turning_points
from .data.cast import CAST
from .data.storytellers import STORYTELLER_CARD, STORYTELLERS
from .data.traits import TRAITS
from .personality import personality_text
from .types import Character

FATE_MARK = " (fate)"


def _join(parts: list[str]) -> str:
    if len(parts) < 2:
        return "".join(parts)

    return ", ".join(parts[:-1]) + " and " + parts[-1]


def _count(number: int, one: str, many: str) -> str:
    return f"one {one}" if number == 1 else f"{number} {many}"


def _opening(character: Character, name: str, rng: random.Random) -> str:
    teller = next((f for f in STORYTELLERS if f in character["flags"]), None)
    told = f", as told by {STORYTELLERS[teller]['name']}" if teller else ""
    nature = personality_text(character)
    start = rng.choice(
        [
            f"This is the life of {name}{told}.",
            f"Here is what became of {name}{told}.",
            f"Let it be written down about {name}{told}.",
        ]
    )

    return f"{start} By nature: {nature}."


def _moments(rng: random.Random) -> str:
    # The first day's storyteller vote isn't part of the story itself.
    history = [r for r in database.get_life_history() if r["event_id"] != STORYTELLER_CARD]

    if not history:
        return "Not very much had happened yet."

    first = history[0]
    lines = [f"It began, at {first['age'] or 16}, with “{first['event_title']}”."]
    best = [row for row in history if row["dice"] == 20]
    worst = [row for row in history if row["dice"] == 1]

    if best:
        row = rng.choice(best)
        lines.append(
            f"Their finest hour was “{row['event_title']}”, when the channel chose "
            f"to {_choice(row['chosen_option'])} and the dice gave a perfect twenty."
        )

    if worst:
        row = rng.choice(worst)
        lines.append(
            f"The less said about “{row['event_title']}” the better, though people "
            f"still do: they chose to {_choice(row['chosen_option'])} and rolled a one."
        )

    return " ".join(lines)


def _choice(label: str | None) -> str:
    text = (label or "do nothing").removesuffix(FATE_MARK)
    return f"“{text[:1].lower()}{text[1:]}”"


def _people(character: Character) -> str:
    lines = []

    if character["partner"] != "single":
        lines.append(f"They ended their days {character['partner']}")
    else:
        lines.append("They ended their days single")

    if character.get("lovers"):
        lines[0] += f", with {_count(character['lovers'], 'lover', 'lovers')} besides"

    family = []

    if character["children"]:
        family.append(_count(character["children"], "child", "children"))

    if character["pets"]:
        family.append(_count(character["pets"], "pet", "pets"))

    lines[0] += "."

    if family:
        lines.append(f"They left {_join(family)}.")

    cast = database.get_cast()
    known = {r: p for r, p in cast.items() if p["met"] == "met" and r in CAST}

    if known:
        fan = max(known, key=lambda r: known[r]["opinion"])
        foe = min(known, key=lambda r: known[r]["opinion"])

        if known[fan]["opinion"] > 0:
            lines.append(f"{known[fan]['name']} will miss them.")

        if known[foe]["opinion"] < 0:
            lines.append(f"{known[foe]['name']} will say they won't.")

    return " ".join(lines)


def _made_of_it(character: Character) -> str:
    lines = []
    quirks = [TRAITS[f]["name"].lower() for f in character["flags"] if f.startswith("quirk_")]

    if quirks:
        lines.append(f"Along the way they became someone who {_join(quirks)}.")

    # The story's own secrets stay secret: only the plain turning points.
    points = [p for p in turning_points() if p["event_title"]]

    if points:
        point = points[0]
        lines.append(
            f"Looking back, much of it can be traced to day {point['day']}, "
            f"“{point['event_title']}”."
        )

    return " ".join(lines)


def life_story(character: Character, name: str, cause: str | None) -> list[str]:
    """The life as a few paragraphs, in the order to read them."""

    rng = random.Random(f"{character.get('fate_seed', 0)}:biography")
    ending = (
        f"They lived to {character['age']}, through {character['day']} days of other "
        f"people's decisions. The end: {(cause or 'unknown').rstrip('.')}."
    )
    paragraphs = [
        _opening(character, name, rng),
        _moments(rng),
        _made_of_it(character),
        _people(character),
        ending,
    ]

    return [paragraph for paragraph in paragraphs if paragraph]
