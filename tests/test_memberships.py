"""
Faction stories (engine/memberships.py): at most one a life, each story can
be played to the end without leaving working flags behind, and membership
is possible but never certain.
"""

import random

import pytest

import database
import engine
from engine.types import Character, Event

# A story's working flags start with this.
PREFIXES = {
    "council": "mole_",
    "neighbours": "battle_",
    "vampires": "household_",
    "frogs": "pond_",
    "cult": "ascent_",
}
# A war has to be a long one.
CARDS_IN_A_WAR = 10


def cards_of(faction: str) -> dict[str, Event]:
    folder = engine.MEMBERSHIPS[faction]["folder"]
    return {i: card for i, card in engine.RAW_EVENTS.items() if card["category"] == folder}


def play_through(faction: str) -> list[str]:
    """Play a story to its end, picking at random. Returns the cards played."""

    event = engine.RAW_EVENTS[engine.MEMBERSHIPS[faction]["first_card"]]
    played: list[str] = []

    while True:
        character = database.get_character()
        keys = {option["key"] for option in event["options"]}
        options = [o for o in engine.available_options(event, character) if o.get("key") in keys]
        option = random.choice(options)
        result = engine.resolve_option(option, character)
        played.append(event["id"])

        # What day.py does with flags and follow-ups, without the rest of the day.
        flags = engine.apply_flag_changes(
            character["flags"],
            [*result["flag_changes"], *event.get("sets", {}).get("flags", [])],
        )
        form = result["sets"].get("form", character["form"])
        database.set_character(flags=flags, form=form)
        booked = engine.book_chain_events(event["id"], option, result["outcome"], character["day"])

        if not booked:
            return played

        assert len(booked) == 1, f"{event['id']} books {booked}: a story should go one way"
        database.unschedule(*booked[0])
        event = engine.RAW_EVENTS[booked[0][0]]


def play_many(faction: str, lives: int = 200) -> list[tuple[list[str], set[str]]]:
    random.seed(1)
    runs = []

    for _ in range(lives):
        database.set_character(flags=[], form="human")
        cards = play_through(faction)
        runs.append((cards, set(database.get_character()["flags"])))

    return runs


@pytest.mark.parametrize("faction", PREFIXES)
def test_a_story_reaches_every_card_and_tidies_up(character: Character, faction: str) -> None:
    membership = engine.MEMBERSHIPS[faction]
    runs = play_many(faction, lives=600)
    reached = {card for cards, _ in runs for card in cards}
    story_cards = {i for i, card in cards_of(faction).items() if card.get("followup_only")}

    assert reached == story_cards

    for cards, flags in runs:
        assert len(cards) == len(set(cards)), "no card comes round twice"
        assert not {f for f in flags if f.startswith(PREFIXES[faction])}, cards
        assert engine.STORY_STARTED in flags

    joined = sum(membership["flag"] in flags for _, flags in runs)
    assert 0 < joined < len(runs)


def test_the_war_with_the_neighbours_is_a_long_one(character: Character) -> None:
    fought_to_the_end = [
        len(cards) for cards, flags in play_many("neighbours") if "member_neighbours" in flags
    ]

    assert min(fought_to_the_end) >= CARDS_IN_A_WAR


def test_a_life_gets_only_one_faction_story(character: Character) -> None:
    database.set_character(age=30)
    for faction in engine.MEMBERSHIPS:
        standing = engine.REP_MIN if faction == "neighbours" else engine.REP_MAX
        database.set_reputation(faction, standing)

    random.seed(1)

    for _ in range(2000):
        engine.update_memberships({}, database.get_character())  # type: ignore[typeddict-item]

    assert len(database.get_scheduled()) == 1


def test_strangers_are_not_invited(character: Character) -> None:
    database.set_character(age=30)
    random.seed(1)

    for _ in range(2000):
        engine.update_memberships({}, database.get_character())  # type: ignore[typeddict-item]

    assert database.get_scheduled() == []


def test_leaving_the_followers_ends_the_membership(character: Character) -> None:
    membership = engine.MEMBERSHIPS["cult"]
    database.set_character(flags=[membership["flag"]])

    engine.update_memberships({}, database.get_character())

    assert membership["flag"] not in database.get_character()["flags"]
