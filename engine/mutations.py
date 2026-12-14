"""
Mutations (data/mutations.py): mut_ flags that stack, work like traits
and bring their own option, which some polls offer on top of the
event's own options.
"""

import random
from typing import cast

from .data.constants import MAX_OPTIONS, MENUS
from .data.mutations import MUTATION_OPTION_CHANCE, MUTATIONS, RANDOM_MUTATION
from .stages import form_of
from .types import Character, Event, Mutation, Option


def mutations_of(character: Character) -> list[tuple[str, Mutation]]:
    """The character's mutations as (flag, mutation)."""

    return [(flag, MUTATIONS[flag]) for flag in character["flags"] if flag in MUTATIONS]


def can_mutate(character: Character) -> bool:
    """Frogs and zombies can't get new mutations (no_mutations in data/forms.py)."""

    return not form_of(character).get("no_mutations")


def resolve_random_mutations(changes: list[str], character: Character) -> list[str]:
    """
    Flag changes with "mut_random" swapped for a mutation the character
    doesn't have yet (or dropped, if they have them all). A form that
    can't mutate drops every new mutation.
    """

    if not can_mutate(character):
        return [change for change in changes if not change.startswith("mut_")]

    if RANDOM_MUTATION not in changes:
        return changes

    owned = set(character["flags"]) | set(changes)
    free = [flag for flag in MUTATIONS if flag not in owned]
    result = [change for change in changes if change != RANDOM_MUTATION]

    if free:
        result.append(random.choice(free))

    return result


def mutation_option(event: Event, character: Character, offered: int) -> Option | None:
    """
    The mutation option a poll offers, if any: sometimes, for a mutant,
    one of their mutations' options joins the event's own. Decided from
    the life's fate seed, the day and the event, so it stays the same
    for the whole poll. offered is how many options the poll has already.
    """

    mutations = mutations_of(character)

    if (
        not mutations
        or event.get("no_vote")
        or any(event.get(kind) for kind in MENUS)
        or offered >= MAX_OPTIONS
    ):
        return None

    draw = random.Random(
        f"{character.get('fate_seed', 0)}:{character['day']}:{event['id']}:mutation"
    )

    if draw.random() >= MUTATION_OPTION_CHANCE:
        return None

    flag, mutation = draw.choice(mutations)
    option = cast(Option, dict(mutation["option"]))
    option["mutation"] = flag
    option["event_id"] = event["id"]
    option["category"] = event.get("category", "")

    return option
