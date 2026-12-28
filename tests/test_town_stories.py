"""
The town's longer stories (engine/town_stories.py): the hidden answer can
always be worked out from what the channel is told, the truth decides, and
each story moves on by itself until it's over.
"""

import itertools
from typing import cast

import pytest

import database
import engine
from engine.types import Character, DayReport, Option

DECIDING_CARDS = {
    "impostor": "impostor_confrontation",
    "treasure_map": "treasure_dig",
    "society": "society_first_meeting",
    "long_con": "long_con_big_offer",
}


def play(card: str, key: str | None = None, roll: int = 17) -> DayReport:
    """Play a card on the day it's booked for (today if it isn't), picking an option by key."""

    due = [day for card_id, day in database.get_scheduled() if card_id == card]

    if due:
        database.set_character(day=due[0])

    event = engine.RAW_EVENTS[card]
    keys = [o.get("key") for o in engine.available_options(event, database.get_character())]
    return engine.play_day(event, keys.index(key) if key else 0, roll=roll, omen=None)


def booked() -> list[str]:
    return [card for card, _ in database.get_scheduled()]


def give(*flags: str) -> None:
    database.set_character(flags=[*database.get_character()["flags"], *flags])


@pytest.mark.parametrize("story", DECIDING_CARDS)
@pytest.mark.parametrize("roll", [1, 10, 20])
def test_the_truth_decides_not_the_dice(character: Character, story: str, roll: int) -> None:
    right = engine.hidden_answer(story, character)

    for option in engine.RAW_EVENTS[DECIDING_CARDS[story]]["options"]:
        if "answer" in option:
            result = engine.resolve_option(option, character, roll=roll)
            assert (result["level"] >= engine.MILD_SUCCESS) == (option["answer"] == right)


@pytest.mark.parametrize("story", DECIDING_CARDS)
def test_every_answer_is_offered_and_can_come_up(character: Character, story: str) -> None:
    offered = {
        o["answer"] for o in engine.RAW_EVENTS[DECIDING_CARDS[story]]["options"] if "answer" in o
    }
    drawn = {
        engine.hidden_answer(story, cast(Character, {**character, "fate_seed": seed}))
        for seed in range(300)
    }
    assert offered == drawn == set(engine.ANSWERS[story])


# -----------------------------------
# THE IMPOSTOR
# -----------------------------------


def test_only_the_impostor_has_two_odd_moments(character: Character) -> None:
    for seed in range(50):
        character["fate_seed"] = seed
        people = [role for role, _ in engine.slips_in_order(character)]
        twice = [role for role in engine.SLIPS if people.count(role) == 2]
        assert twice == [engine.hidden_answer("impostor", character)]
        assert set(people) == set(engine.SLIPS)


def test_the_odd_moments_all_show_and_then_the_channel_names_somebody(
    character: Character, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr("engine.impostor.SLIP_CHANCE", 1)
    play("impostor_clipboard")
    slips = engine.slips_in_order(database.get_character())
    shown = 1  # the first on the night of the clipboard

    for _ in range(len(slips)):
        news = play("quiet_town_morning")["story_news"]
        shown += sum(line.startswith(engine.EMOJI.ODD_MOMENT) for line in news)
        assert shown <= len(slips)

    assert shown == len(slips)

    swapped = engine.hidden_answer("impostor", database.get_character())
    event = engine.RAW_EVENTS[engine.IMPOSTOR_CONFRONTATION]
    key = next(o["key"] for o in event["options"] if o.get("answer") == swapped)
    report = play(engine.IMPOSTOR_CONFRONTATION, key)

    assert "impostor_unmasked" in report["character_after"]["flags"]
    assert any(engine.CAST[swapped]["name"] in line for line in report["story_news"])
    assert engine.impostor_text(report["character_after"]) is None


# -----------------------------------
# THE TREASURE MAP
# -----------------------------------


def test_any_three_pieces_leave_one_place(character: Character) -> None:
    for seed, pieces in itertools.product(
        range(30), itertools.combinations(engine.MAP_PIECES, engine.PIECES_TO_READ_THE_MAP)
    ):
        character["fate_seed"] = seed
        character["flags"] = [f"map_piece_{piece}" for piece in pieces]
        fits = [site for site in engine.DIG_SITES if engine.fits_map(site, character)]
        assert fits == [engine.hidden_answer("treasure_map", character)]


def test_the_dig_waits_for_the_third_piece_and_ends_the_hunt(character: Character) -> None:
    for card, waiting in (
        ("treasure_sofa", True),
        ("treasure_gull", True),
        ("treasure_jumble", False),
    ):
        report = play(card)
        assert any("quarter of the map says" in line for line in report["story_news"])
        assert (engine.TREASURE_DIG not in booked()) == waiting

    report = play(engine.TREASURE_DIG, engine.hidden_answer("treasure_map", character_now()))
    flags = report["character_after"]["flags"]
    assert "treasure_found" in flags and engine.TREASURE_HUNTER not in flags


def character_now() -> Character:
    return database.get_character()


# -----------------------------------
# THE ORDER OF THE LEFT SPOON
# -----------------------------------


def test_tuts_always_leave_the_right_manners_possible_within_three_meetings() -> None:
    """Someone who counts the tuts always gets in by the last meeting, whatever they try first."""

    for right, first in itertools.product(engine.MANNERS, repeat=2):
        left = [m for m in engine.MANNERS if engine.tuts(first, m) == engine.tuts(first, right)]
        # Some second try tells everything that's left apart, or is right itself.
        assert any(
            sum(engine.tuts(second, m) == engine.tuts(second, right) for m in left) == 1
            for second in engine.MANNERS
        )


def test_the_meetings_follow_each_other_and_the_door_shuts_after_the_third(
    character: Character,
) -> None:
    play("society_invitation", "accept")
    right = engine.hidden_answer("society", character_now())
    wrong = next(m for m in engine.MANNERS if m != right)

    for number, meeting in enumerate(engine.SOCIETY_MEETINGS, 1):
        assert meeting in booked()
        report = play(meeting, wrong)
        assert any("tuts" in line for line in report["story_news"])
        assert any("all along" in line for line in report["story_news"]) == (number == 3)

    assert "society_barred" in character_now()["flags"]
    assert not any(meeting in booked() for meeting in engine.SOCIETY_MEETINGS)


# -----------------------------------
# THE WAGER
# -----------------------------------


def make_wager(kind: str) -> None:
    database.save_person("neighbour", engine.CAST["neighbour"]["name"], 0, 1)
    play("wager_offer", kind)
    assert engine.wager_of(character_now()) == kind


def an_option(difficulty: str) -> tuple[str, str]:
    """Some ordinary card and the key of an option of this difficulty on it."""

    return next(
        (event["id"], option["key"])
        for event in engine.RAW_EVENTS.values()
        if event["category"] == "quiet_town" or event["id"] == "treasure_sofa"
        for option in event["options"]
        if option.get("difficulty") == difficulty
    )


def test_a_forbidden_pick_loses_the_wager_but_never_makes_a_debt(character: Character) -> None:
    make_wager("easy")
    database.set_character(money=5)
    card, key = an_option("easy")
    report = play(card, key)

    assert any("wager is lost" in line for line in report["story_news"])
    assert engine.wager_of(character_now()) is None
    assert engine.wager_text(character_now()) is None


def test_the_poll_warns_about_picks_that_lose_the_wager(character: Character) -> None:
    make_wager("easy")
    card, _ = an_option("easy")
    options: list[Option] = engine.RAW_EVENTS[card]["options"]

    for option in options:
        warned = any("loses the wager" in line for line in engine.option_stakes(option))
        assert warned == (option.get("difficulty") == "easy")


def test_keeping_the_promise_wins_the_whole_stake(character: Character) -> None:
    make_wager("easy")
    made_on = database.last_time("wager_offer")["day"]
    database.set_character(day=made_on + engine.WAGER_DAYS)
    report = play("treasure_gull", "let_it_keep_the_map")

    assert any("wager is won" in line for line in report["story_news"])
    assert engine.WAGER_WON in character_now()["flags"]
    assert engine.wager_of(character_now()) is None


def test_cashing_out_ends_the_wager_with_half(character: Character) -> None:
    make_wager("hard")
    made_on = database.last_time("wager_offer")["day"]
    database.set_character(day=made_on + engine.WAGER_HALFWAY_DAY)
    play("treasure_gull", "let_it_keep_the_map")
    assert engine.WAGER_HALFWAY_CARD in booked()

    report = play(engine.WAGER_HALFWAY_CARD, "take_half_and_shake_hands")
    assert any("half the stake" in line for line in report["story_news"])
    assert engine.wager_of(character_now()) is None


# -----------------------------------
# THE OTHER TWO
# -----------------------------------


def test_the_strangers_signs_are_true(character: Character) -> None:
    for seed in range(50):
        character["fate_seed"] = seed
        truth = engine.CON_SIGNS[engine.hidden_answer("long_con", character)]
        assert all(
            sign in pair
            for sign, pair in zip(engine.con_signs(character).values(), truth, strict=True)
        )


@pytest.mark.parametrize("roll", [1, 20])
def test_the_quiet_town_always_reaches_its_end(character: Character, roll: int) -> None:
    for card in ("quiet_town_morning", "quiet_town_afternoon", "quiet_town_evening"):
        play(card, roll=roll)

    assert "quiet_town_over" in character_now()["flags"]
