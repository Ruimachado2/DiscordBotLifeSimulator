"""
The street war saga (events/street_war/) and the Neptune burger: they start
from the alien survey, every card can be reached, and every ending tidies
the saga's flags away.
"""

import database
import engine
from engine.types import Character, Option

SURVEY = "alien_customer_survey"
REVIEW = "give_earth_a_glowing_review"
PRIZE = "ask_what_the_prize_draw_is"
ENDINGS = ["war_peace_party", "war_street_wins", "war_aliens_win", "war_standoff"]
ENDING_FLAGS = {"war_peace", "war_street_won", "war_aliens_won", "war_standoff"}
SAGA_FLAGS = {"war_side_street", "war_side_aliens", "war_diplomat", "war_culprit", "war_hero"}


def option(card_id: str, key: str) -> Option:
    return next(o for o in engine.RAW_EVENTS[card_id]["options"] if o["key"] == key)


def booked(card_id: str) -> list[int]:
    return [day for scheduled_id, day in database.get_scheduled() if scheduled_id == card_id]


def saga_cards() -> dict[str, engine.types.Event]:
    return {
        card_id: card
        for card_id, card in engine.RAW_EVENTS.items()
        if card["category"] == "street_war"
    }


def follow_ups(card: engine.types.Event) -> set[str]:
    return {
        option[field]["event"]
        for option in card["options"]
        for field in ("followup", "failure_followup")
        if field in option
    }


def test_only_a_natural_1_on_the_glowing_review_starts_the_war(character: Character) -> None:
    review = option(SURVEY, REVIEW)

    engine.book_chain_events(SURVEY, review, "High success", day=10)
    assert booked("war_arrival") == []

    engine.book_chain_events(SURVEY, review, "Extreme failure", day=10)
    assert booked("war_arrival") == [11]


def test_every_saga_card_can_be_reached_from_the_arrival() -> None:
    cards = saga_cards()
    reached, queue = set(), ["war_arrival"]

    while queue:
        card_id = queue.pop()

        if card_id not in reached:
            reached.add(card_id)
            queue += follow_ups(cards[card_id])

    assert reached == set(cards)


def test_every_saga_card_is_only_a_follow_up() -> None:
    for card in saga_cards().values():
        assert card.get("followup_only")


def test_every_ending_sets_its_flag_and_clears_the_saga_whatever_the_roll() -> None:
    for card_id in ENDINGS:
        for each in engine.RAW_EVENTS[card_id]["options"]:
            for sets in (each["sets"], each["failure_sets"]):
                flags = set(sets["flags"])

                assert flags & ENDING_FLAGS
                assert {f"-{flag}" for flag in SAGA_FLAGS} <= flags


def test_only_a_high_success_on_the_prize_draw_books_the_trip_to_neptune(
    character: Character,
) -> None:
    prize = option(SURVEY, PRIZE)

    for outcome in ("Mild success", "Extreme success", "High failure"):
        engine.book_chain_events(SURVEY, prize, outcome, day=10)
        assert booked("alien_neptune_burger") == []

    engine.book_chain_events(SURVEY, prize, "High success", day=10)
    assert len(booked("alien_neptune_burger")) == 1
