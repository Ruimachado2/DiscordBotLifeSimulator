"""
Names in card text: the names of the partner, lovers, children, pets, best
friend and the recurring cast, and filling in {partner}, {child}...
placeholders.
"""

import json
import random
from collections.abc import Mapping
from typing import Any, cast

import database

from .cast import cast_names
from .data import names as name_lists
from .data.constants import PLACEHOLDER_PATTERN, TEXT_FIELDS
from .data.posts import POSTS
from .data.tokens import FAVOUR_MAX, NAMED_FAVOUR
from .echoes import echo_values
from .hedge_war import war_values
from .mystery import case_values
from .song_contest import jury_values
from .town_stories import con_signs
from .town_ties import town_values
from .types import Character, Event, Option

# The names in a life: {"self", "partner", "friend": name,
# "lovers", "children", "pets": [names]} (only those who exist).
Names = dict[str, Any]


def cast_names_of(character: Character) -> Names:
    return json.loads(character.get("cast_names") or "{}")


def _new_name(pool: list[str], taken: set[str | None]) -> str:
    free = [name for name in pool if name not in taken] or pool
    return random.choice(free)


def _claim_name(key: str) -> str | None:
    """
    The name a player picked with a token for the next of these
    ("partner", "children", "pets"), if any (tokens.py). Using it marks
    it used and the character likes the player a little more for it.
    """

    for action in database.get_token_actions("name"):
        kind, _, name = (action["target"] or "").partition(":")

        if kind == key:
            database.set_token_target(action["id"], f"used:{key}:{name}")
            player = database.get_player(action["user_id"])
            favour = min(FAVOUR_MAX, player["favour"] + NAMED_FAVOUR)
            database.set_player(action["user_id"], favour=favour)
            return name

    return None


def name_best_friend(name: str) -> None:
    """Give the new best friend the name their card asks for."""

    names = cast_names_of(database.get_character())
    names["friend"] = name
    database.set_character(cast_names=json.dumps(names))


def name_partner(name: str) -> None:
    """Give the new partner the name their card asks for."""

    names = cast_names_of(database.get_character())
    names["partner"] = name
    database.set_character(cast_names=json.dumps(names))


def sync_names(character: Character | None = None) -> Names:
    """
    Give names to people and pets who just joined the character's life,
    and forget those who left. Saves and returns the names.
    """

    if character is None:
        character = database.get_character()

    names = cast_names_of(character)
    old = json.dumps(names, sort_keys=True)
    taken = {
        names.get("self"),
        names.get("partner"),
        names.get("friend"),
        *names.get("children", []),
        *names.get("lovers", []),
    }

    if not names.get("self"):
        names["self"] = _new_name(name_lists.PEOPLE_NAMES, taken)

    # Lovers leave from the front, so the one cards call {lover} is the
    # one who goes. A new partner on the same day is a lover stepping up,
    # so they keep their name.
    lovers = names.get("lovers", [])
    gone = lovers[: max(0, len(lovers) - character.get("lovers", 0))]
    names["lovers"] = lovers[len(gone) :]

    if character["partner"] == "single":
        names.pop("partner", None)
    elif not names.get("partner"):
        names["partner"] = (
            gone[0] if gone else _claim_name("partner") or _new_name(name_lists.PEOPLE_NAMES, taken)
        )

    if "best_friend" in character["flags"]:
        if not names.get("friend"):
            names["friend"] = _new_name(name_lists.PEOPLE_NAMES, taken)
    else:
        names.pop("friend", None)

    for key, count, pool in (
        ("lovers", character.get("lovers", 0), name_lists.PEOPLE_NAMES),
        ("children", character["children"], name_lists.PEOPLE_NAMES),
        ("pets", character["pets"], name_lists.PET_NAMES),
    ):
        group = names.get(key, [])[: max(0, count)]

        while len(group) < count:
            claimed = _claim_name(key) if key != "lovers" else None
            group.append(claimed or _new_name(pool, taken | set(group)))
            taken.add(group[-1])

        names[key] = group

    if json.dumps(names, sort_keys=True) != old:
        database.set_character(cast_names=json.dumps(names))

    return names


def name_values(character: Character) -> dict[str, str]:
    """What each placeholder becomes for this character right now."""

    names = cast_names_of(character)
    values = {
        "name": character.get("life_name") or names.get("self"),
        "partner": names.get("partner") if character["partner"] != "single" else None,
        "lover": (names.get("lovers") or [None])[0] if character.get("lovers") else None,
        "child": (names.get("children") or [None])[0],
        "pet": (names.get("pets") or [None])[0],
        "friend": names.get("friend") if "best_friend" in character["flags"] else None,
    }

    # The recurring cast ({rival}, {mentor}...): named when a life starts.
    values.update(cast_names())

    # Jobs around town that can change hands ({mayor}, {vicar}, {landlord}).
    for post, (flag, first, successor) in POSTS.items():
        values[post] = successor if flag in character["flags"] else first
    # The town mystery ({case}, {case_story}, {case_scene}).
    values.update(case_values(character))
    # What gives the charming stranger away ({con_sign_1}...).
    values.update(con_signs(character))

    # The henchperson (henchperson.py), once hired.
    hench = database.get_henchperson() if "has_henchperson" in character["flags"] else None
    values["hench"] = hench["name"] if hench else None

    # Who is pals, feuding or courting in town (town_ties.py).
    values.update(town_values())

    return {key: value or name_lists.NAME_FALLBACKS[key] for key, value in values.items()}


def fill_text(text: str, values: Mapping[str, object]) -> str:
    return PLACEHOLDER_PATTERN.sub(lambda m: str(values.get(m.group(1), m.group(0))), text)


def personalise_event(event: Event, character: Character) -> Event:
    """
    A copy of the event with {partner}, {pet}... filled in with this
    character's names. Safe to call more than once.
    """

    cast_names = {
        **name_values(character),
        **echo_values(event, character),
        **jury_values(event),
        **war_values(event, character),
    }
    event_copy = event.copy()
    event_copy["title"] = fill_text(event["title"], cast_names)
    event_copy["description"] = fill_text(event["description"], cast_names)
    event_copy["options"] = []

    for option in event["options"]:
        # The text fields are named by a variable, so mypy sees a plain dict.
        shown = cast(dict[str, Any], option.copy())

        for field in TEXT_FIELDS:
            if isinstance(shown.get(field), str):
                shown[field] = fill_text(shown[field], cast_names)

        if "text_variants" in shown:
            shown["text_variants"] = [
                {
                    key: fill_text(value, cast_names) if isinstance(value, str) else value
                    for key, value in variant.items()
                }
                for variant in shown["text_variants"]
            ]

        event_copy["options"].append(cast(Option, shown))

    return event_copy
