"""
Cards that say what they follow on from ("after"): the engine books them
for a later day when it happens.
"""

import copy
import random

import database
import engine
from engine.types import Character, Event, Option

OFFER = "heist_the_offer"
CREW = "heist_the_crew"


def option(card_id: str, key: str) -> Option:
    return next(o for o in engine.RAW_EVENTS[card_id]["options"] if o["key"] == key)


def booked(card_id: str) -> list[int]:
    return [day for scheduled_id, day in database.get_scheduled() if scheduled_id == card_id]


def test_signing_up_books_the_crew_for_tomorrow_on_any_outcome(character: Character) -> None:
    for outcome in ("Extreme success", "Mild failure", "Extreme failure"):
        engine.book_chain_events(OFFER, option(OFFER, "sign_up"), outcome, day=10)
        assert booked(CREW) == [11]
        database.unschedule(CREW, 99)


def test_a_bigger_cut_only_books_the_crew_on_a_win(character: Character) -> None:
    cut = option(OFFER, "demand_a_bigger_cut")

    engine.book_chain_events(OFFER, cut, "High failure", day=10)
    assert booked(CREW) == []

    engine.book_chain_events(OFFER, cut, "Mild success", day=10)
    assert booked(CREW) == [11]


def test_an_option_nobody_follows_books_nothing(character: Character) -> None:
    engine.book_chain_events(OFFER, option(OFFER, "politely_say_no"), "High success", day=10)

    assert booked(CREW) == []


def test_the_same_card_is_not_booked_twice(character: Character) -> None:
    sign_up = option(OFFER, "sign_up")

    engine.book_chain_events(OFFER, sign_up, "High success", day=10)
    engine.book_chain_events(OFFER, sign_up, "High success", day=10)

    assert booked(CREW) == [11]


def test_a_card_with_after_is_never_drawn_at_random() -> None:
    assert engine.RAW_EVENTS[CREW]["followup_only"] is True


def test_a_random_wait_stays_in_range(character: Character) -> None:
    trigger = {"event": OFFER, "in_days": [2, 4]}
    random.seed(5)

    assert {engine.chains._wait_days(trigger) for _ in range(50)} == {2, 3, 4}


def test_the_checker_refuses_bad_triggers() -> None:
    card: Event = copy.deepcopy(engine.RAW_EVENTS[CREW])
    card["after"] = [
        {"event": "no_such_card"},
        {"event": OFFER, "in_days": 0},
        {"event": OFFER, "option": "sign_up", "outcome": "triumph"},
        {"event": CREW},
        {"outcome": "win"},
    ]

    problems = engine.chain_problems(card)

    assert len(problems) == 5
    assert any("unknown event" in p for p in problems)
    assert any("in_days" in p for p in problems)
    assert any("triumph" in p for p in problems)
    assert any("follow itself" in p for p in problems)
    assert any("needs an 'event'" in p for p in problems)


def test_playing_the_offer_books_the_crew_and_the_crew_then_happens(character: Character) -> None:
    """The whole path: a real day books the follower, and it is drawn the next day."""

    day = character["day"]
    sign_up = next(
        i for i, o in enumerate(engine.RAW_EVENTS[OFFER]["options"]) if o["key"] == "sign_up"
    )

    report = engine.play_day(engine.RAW_EVENTS[OFFER], sign_up, roll=10, omen=None)

    assert (CREW, day + 1) in report["scheduled"]
    assert booked(CREW) == [day + 1]
    assert database.has_happened(OFFER, option_key="sign_up")

    tomorrow = database.get_character()
    tomorrow.update(happiness=50, health=80, stress=20, money=100, age=30)
    database.set_character(**{k: tomorrow[k] for k in ("happiness", "health", "stress", "money")})

    drawn = engine.choose_event(database.get_character())

    assert drawn["id"] == CREW
