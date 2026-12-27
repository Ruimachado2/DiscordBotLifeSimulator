"""
The town mystery (engine/mystery.py): the clues always point to exactly one
suspect, the truth decides an accusation whatever the dice say, and the case
moves on by itself until it's closed.
"""

import random

import pytest

import database
import engine
from engine.types import Character, Option

FIRST, LAST_GO = "mystery_accusation", "mystery_second_accusation"
ALL_CLUES = [f"clue_{fact}" for fact in engine.FACTS]


def accuse(suspect: str, card: str = FIRST) -> Option:
    return next(o for o in engine.RAW_EVENTS[card]["options"] if o.get("accuses") == suspect)


def an_innocent(character: Character) -> str:
    return next(s for s in engine.SUSPECTS if s != engine.culprit_of(character))


def booked() -> list[str]:
    return [card for card, _ in database.get_scheduled() if card in engine.MYSTERY_CARDS]


def play(
    card: str, option: Option | None = None, roll: int | None = None
) -> engine.types.DayReport:
    """Play a card of the case on the day it's booked for, picking an option (the first by default)."""

    due = [day for card_id, day in database.get_scheduled() if card_id == card]

    if due:
        database.set_character(day=due[0])

    character = database.get_character()
    event = engine.RAW_EVENTS[card]
    keys = [o.get("key") for o in engine.available_options(event, character)]
    index = keys.index(option["key"]) if option else 0
    return engine.play_day(event, index, roll=roll, omen=None)


def test_all_three_clues_leave_one_suspect_whoever_did_it(character: Character) -> None:
    character["flags"] = ALL_CLUES

    for seed in range(100):
        character["fate_seed"] = seed
        fits = [s for s in engine.SUSPECTS if engine.fits_clues(s, character)]
        assert fits == [engine.culprit_of(character)]


def test_every_suspect_and_every_case_can_come_up(character: Character) -> None:
    culprits, cases = set(), set()

    for seed in range(200):
        character["fate_seed"] = seed
        culprits.add(engine.culprit_of(character))
        cases.add(engine.case_of(character)["name"])

    assert culprits == set(engine.SUSPECTS)
    assert cases == {case["name"] for case in engine.CASES.values()}


@pytest.mark.parametrize("roll", [1, 2, 10, 19, 20])
def test_the_truth_decides_an_accusation_not_the_dice(character: Character, roll: int) -> None:
    right = engine.resolve_option(accuse(engine.culprit_of(character)), character, roll=roll)
    wrong = engine.resolve_option(accuse(an_innocent(character)), character, roll=roll)

    assert right["level"] >= engine.MILD_SUCCESS
    assert "mystery_solved" in right["flag_changes"]
    assert wrong["level"] <= engine.MILD_FAILURE
    assert "mystery_solved" not in wrong["flag_changes"]


def test_both_accusation_cards_offer_every_suspect() -> None:
    for card in (FIRST, LAST_GO):
        offered = {o["accuses"] for o in engine.RAW_EVENTS[card]["options"] if "accuses" in o}
        assert offered == set(engine.SUSPECTS)


def test_the_last_go_always_closes_the_case(character: Character) -> None:
    for option in engine.RAW_EVENTS[LAST_GO]["options"]:
        for roll in (1, 10, 20):
            flags = engine.resolve_option(option, character, roll=roll)["flag_changes"]
            assert "-mystery_open" in flags
            assert ("mystery_solved" in flags) != ("mystery_unsolved" in flags)


def test_the_case_opens_on_its_day_and_waits_while_away(character: Character) -> None:
    today = engine.mystery_day(database.get_character())
    database.set_character(day=today - 2, place="flumpania", place_day=today - 2)
    event = engine.RAW_EVENTS["mystery_opens"]

    engine.play_day(event, None, omen=None)
    assert booked() == []

    database.set_character(day=today, place="home")
    engine.play_day(event, None, omen=None)
    assert booked() == ["mystery_opens"]


def test_a_case_runs_to_its_end_and_tells_the_truth_only_then(character: Character) -> None:
    database.set_character(day=engine.mystery_day(database.get_character()))
    culprit = engine.culprit_of(database.get_character())
    name = engine.CAST[culprit]["name"]

    play("mystery_opens")
    assert booked() == ["mystery_scene"]

    for card, following in zip(engine.MYSTERY_CARDS[1:4], engine.MYSTERY_CARDS[2:5], strict=True):
        report = play(card, roll=15)
        assert booked() == [following]
        assert not any("It was" in line and name in line for line in report["mystery_news"])

    report = play(FIRST, accuse(culprit), roll=2)
    after = report["character_after"]

    assert "mystery_solved" in after["flags"] and "mystery_open" not in after["flags"]
    assert booked() == []
    assert any(name in line for line in report["mystery_news"])
    assert engine.mystery_text(after) is None


def test_a_wrong_accusation_clears_them_costs_their_opinion_and_leaves_one_more_go(
    character: Character,
) -> None:
    for card in engine.MYSTERY_CARDS[:4]:
        play(card)

    accused = an_innocent(database.get_character())
    database.save_person(accused, engine.CAST[accused]["name"], 0, 1)
    report = play(FIRST, accuse(accused), roll=20)

    assert engine.cleared_suspects() == [accused]
    assert database.get_cast()[accused]["opinion"] < 0
    assert booked() == [LAST_GO]
    assert not any("It was" in line for line in report["mystery_news"])


def test_a_suspect_never_met_stays_unmet_when_accused(character: Character) -> None:
    for card in engine.MYSTERY_CARDS[:4]:
        play(card)

    accused = an_innocent(database.get_character())
    play(FIRST, accuse(accused))

    assert database.get_cast()[accused]["met"] == 0


def test_any_clue_becomes_one_not_found_yet(character: Character) -> None:
    random.seed(3)
    play("mystery_opens")
    found = [*ALL_CLUES[:2], "mystery_open", "clue_any"]
    database.set_character(flags=found)
    report = engine.play_day(engine.RAW_EVENTS["mystery_scene"], None, omen=None)
    flags = report["character_after"]["flags"]

    assert set(ALL_CLUES) <= set(flags)
    assert "clue_any" not in flags
    assert len(report["mystery_news"]) == 1


def test_the_case_file_fits_in_a_discord_field(character: Character) -> None:
    """A Discord embed field holds 1024 characters."""

    character["flags"] = ["mystery_open", *ALL_CLUES]

    for seed in range(100):
        character["fate_seed"] = seed
        text = engine.mystery_text(character)
        assert text is not None
        assert len(text) + len(engine.SUSPECTS) * len(" (accused, and cleared)") <= 1024
