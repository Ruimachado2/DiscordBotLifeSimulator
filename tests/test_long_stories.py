"""
The four long stories (the song contest, the roundabout expedition, the
secret letters and the appliances' march): every card can be reached, no
working flag is left behind or set for nothing, and the song contest's
juries go by the character's real standing.
"""

import random

import pytest

import database
import engine
from engine.data.song_contest import JURIES, JURY_BONUS_MAX, JURY_CARD, JURY_POINTS_MAX
from engine.types import Character, Event

# folder: (first card, prefixes of its working flags, how it can end)
STORIES = {
    "song_contest": ("song_the_envelope", ("song_",), {"won_song_contest", "song_nil_points"}),
    "roundabout_expedition": (
        "trip_nobody_has_seen_the_middle",
        ("trip_",),
        {"reached_the_middle"},
    ),
    "secret_letters": ("letters_doreen_asks", ("letters_",), {"street_romance"}),
    "appliance_march": ("march_empty_kitchen", ("march_",), {"saw_the_sea"}),
}
SETS_FIELDS = ("sets", "failure_sets", "choice_sets", "critical_failure_sets")
LUCK = {"always lucky": 19, "never lucky": 3, "a natural 1 every time": 1, "any luck": None}


def cards_of(folder: str) -> dict[str, Event]:
    return {i: card for i, card in engine.RAW_EVENTS.items() if card["category"] == folder}


def working_flags(flags: set[str], folder: str) -> set[str]:
    _, prefixes, endings = STORIES[folder]
    return {flag for flag in flags if flag.startswith(prefixes)} - endings


def play_through(folder: str, roll: int | None) -> list[str]:
    """Play a story to its end, picking at random. Returns the cards played."""

    event = engine.RAW_EVENTS[STORIES[folder][0]]
    played: list[str] = []

    while True:
        character = database.get_character()
        keys = {option["key"] for option in event["options"]}
        options = [o for o in engine.available_options(event, character) if o.get("key") in keys]
        option = random.choice(options)
        result = engine.resolve_option(option, character, roll=roll)
        played.append(event["id"])

        # What day.py does with flags and follow-ups, without the rest of the day.
        flags = engine.apply_flag_changes(
            character["flags"],
            [*result["sets"].get("flags", []), *event.get("sets", {}).get("flags", [])],
        )
        database.set_character(flags=flags)
        booked = engine.book_chain_events(event["id"], option, result["outcome"], character["day"])

        if not booked:
            return played

        assert len(booked) == 1, f"{event['id']} books {booked}: a story should go one way"
        database.unschedule(*booked[0])
        event = engine.RAW_EVENTS[booked[0][0]]


@pytest.mark.parametrize("folder", STORIES)
def test_every_card_follows_on_from_the_first(folder: str) -> None:
    cards = cards_of(folder)
    first = STORIES[folder][0]
    reached, grew = {first}, True

    while grew:
        grew = False

        for card_id, card in cards.items():
            if card_id not in reached and any(
                trigger["event"] in reached for trigger in engine.triggers_of(card)
            ):
                reached.add(card_id)
                grew = True

    assert reached == set(cards)
    assert cards[first].get("once")


@pytest.mark.parametrize("folder", STORIES)
def test_every_working_flag_is_used_later(folder: str) -> None:
    cards = cards_of(folder)
    given: set[str] = set()
    needed: set[str] = set()

    for card in cards.values():
        for option in card["options"]:
            for field in SETS_FIELDS:
                flags = option.get(field, {}).get("flags", [])
                given |= {flag for flag in flags if not flag.startswith("-")}

            for conditions in (
                option.get("conditions", {}),
                *(variant["conditions"] for variant in option.get("text_variants", [])),
            ):
                needed |= set(conditions.get("flags", []))

    assert working_flags(given, folder) <= needed


@pytest.mark.parametrize("roll", LUCK.values(), ids=LUCK.keys())
@pytest.mark.parametrize("folder", STORIES)
def test_a_story_ends_and_tidies_up(character: Character, folder: str, roll: int | None) -> None:
    random.seed(1)

    for _ in range(25):
        database.set_character(flags=["pet_toaster", "item_gym"])
        cards = play_through(folder, roll)
        flags = set(database.get_character()["flags"])

        assert len(cards) == len(set(cards)), "no card comes round twice"
        assert not working_flags(flags, folder), cards


def test_the_juries_go_by_real_standing(character: Character) -> None:
    final = engine.RAW_EVENTS[JURY_CARD]
    option = engine.available_options(final, character)[0]

    assert engine.jury_modifiers(option) == [], "strangers neither help nor hurt"

    for faction in JURIES:
        database.set_reputation(faction, engine.REP_MAX)

    assert engine.jury_bonus() == JURY_BONUS_MAX
    shown = engine.personalise_event(final, character)["description"]
    assert shown.count(f"**{JURY_POINTS_MAX}**") == len(JURIES)
    assert "{" not in shown

    for faction in JURIES:
        database.set_reputation(faction, engine.REP_MIN)

    assert engine.jury_bonus() == -JURY_BONUS_MAX


def test_the_juries_only_vote_in_the_final(character: Character) -> None:
    database.set_reputation("geese", engine.REP_MAX)

    for card_id, card in cards_of("song_contest").items():
        if card_id != JURY_CARD:
            assert all(engine.jury_modifiers(option) == [] for option in card["options"])
