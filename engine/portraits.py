"""
Portraits (data/portraits.py): which characters a card features, so the
poll can show the picture an admin gave them, and who has appeared in
this life, for /gallery. The pictures themselves are kept by the
Discord side; the engine only knows who is in the story.
"""

import re

import database
from events import EVENTS

from .data.constants import TEXT_FIELDS
from .data.names import NAME_FALLBACKS
from .data.portraits import PORTRAITS
from .names import name_values
from .options import available_options
from .types import Appearance, Character, Event

# Cards as written, with their {placeholders} still in, by id.
RAW_EVENTS: dict[str, Event] = {event["id"]: event for event in EVENTS}

WORDS = {
    portrait: re.compile(r"\b(" + "|".join(map(re.escape, info["words"])) + r")\b")
    for portrait, info in PORTRAITS.items()
    if info.get("words")
}


def _texts(event: Event, character: Character) -> str:
    """All the text players see on this card's poll, placeholders and all."""

    texts = [event["title"], event["description"]]

    for option in available_options(event, character):
        texts += [str(option.get(field, "")) for field in TEXT_FIELDS]

    return "\n".join(texts)


def featured_portraits(event: Event, character: Character) -> list[str]:
    """
    The cast characters this card's poll features, in PORTRAITS order (the
    first one with a picture is the one the poll shows).
    """

    raw = RAW_EVENTS.get(event["id"], event)
    text = _texts(raw, character)
    featured = []

    for portrait, info in PORTRAITS.items():
        if (
            ("placeholder" in info and "{" + info["placeholder"] + "}" in text)
            or (portrait in WORDS and WORDS[portrait].search(text))
            or raw.get("category") in info.get("categories", [])
            or ("ambush" in info and raw.get("ambush") == info["ambush"])
        ):
            featured.append(portrait)

    return featured


def portrait_name(portrait: str, character: Character) -> str:
    """What the character is called right now ("Pib", or this life's rival's name)."""

    info = PORTRAITS[portrait]

    if "name" in info:
        return info["name"]

    return name_values(character).get(info.get("placeholder", ""), info["title"])


def note_appearances(event: Event, character: Character) -> list[str]:
    """
    Save everyone this card features as having appeared in the life,
    except someone only named by a stand-in ("your best friend") because
    they don't exist yet.
    """

    featured = []

    for portrait in featured_portraits(event, character):
        name = portrait_name(portrait, character)
        placeholder = PORTRAITS[portrait].get("placeholder")

        if placeholder and name == NAME_FALLBACKS.get(placeholder):
            continue

        database.save_appearance(portrait, name, character["day"])
        featured.append(portrait)

    return featured


def gallery() -> list[Appearance]:
    """Everyone who has appeared in this life, first met first."""

    return [
        {
            "portrait": row["portrait"],
            "name": row["name"],
            "title": PORTRAITS[row["portrait"]]["title"],
            "emoji": PORTRAITS[row["portrait"]]["emoji"],
            "first_day": row["first_day"],
            "times": row["times"],
        }
        for row in database.get_appearances()
        if row["portrait"] in PORTRAITS
    ]
