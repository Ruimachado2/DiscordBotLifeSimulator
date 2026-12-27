"""
The ghost, the robot, the garden gnome and the portrait: there's always
a way in, a way out and something to do.
"""

import pytest

import database
import engine
from engine.data.phoenix_amulet import PHOENIX_FLAG
from engine.types import Character, Event, Option

FORMS = ("ghost", "robot", "gnome", "portrait")

# Forms that only have their own cards need enough of them.
OWN_EVENTS_ONLY = ("gnome", "portrait")
FEWEST_CARDS = 8


def option_sets(option: Option) -> list[dict]:
    return [value for field, value in option.items() if field.endswith("sets")]


def turns_into(event: Event, form: str) -> bool:
    return any(s.get("form") == form for o in event["options"] for s in option_sets(o))


@pytest.mark.parametrize("form", FORMS)
def test_there_is_a_way_in_and_only_for_humans(form: str) -> None:
    ways_in = [card for card in engine.RAW_EVENTS.values() if turns_into(card, form)]

    assert len(ways_in) >= 1
    assert all(card["conditions"]["form"] == "human" for card in ways_in)


@pytest.mark.parametrize("form", FORMS)
def test_there_is_a_way_out_that_gets_likelier(form: str) -> None:
    """These forms never die of old age, so nobody may be stuck in one."""

    ways_out = [
        card
        for card in engine.RAW_EVENTS.values()
        if card.get("forms") == [form] and turns_into(card, "human")
    ]

    assert ways_out
    assert all(card["weight_grows"] > 0 for card in ways_out)
    assert all("conditions" not in card for card in ways_out)


@pytest.mark.parametrize("form", OWN_EVENTS_ONLY)
def test_a_form_that_cannot_move_has_enough_to_do(character: Character, form: str) -> None:
    character["form"] = form
    events, rule = engine.eligible_events(character, set(), set())

    assert rule == "normal"
    assert len(events) >= FEWEST_CARDS
    assert all(form in event["forms"] for event in events)


@pytest.mark.parametrize("form", OWN_EVENTS_ONLY)
def test_cards_for_a_form_without_money_never_ask_for_any(form: str) -> None:
    for card in engine.RAW_EVENTS.values():
        if card.get("forms") == [form]:
            for option in card["options"]:
                assert "money" not in option["effects"], card["id"]
                assert "money_lost" not in option, card["id"]


@pytest.mark.parametrize("form", FORMS)
def test_none_of_them_can_mutate(character: Character, form: str) -> None:
    character["form"] = form

    assert not engine.can_mutate(character)


def test_a_robot_never_heals_by_itself(character: Character) -> None:
    character.update(form="robot", health=50)
    changes = [change.get("health", 0) for _, change in engine.daily_upkeep(character)]

    assert sum(changes) < 0


def test_only_a_robot_that_needs_it_is_offered_a_service(character: Character) -> None:
    def offered() -> bool:
        choices = engine.menu_entries("activity", character)
        return any(choice["event_id"] == "activity_robot_service" for choice in choices)

    character.update(health=50, money=500)
    assert not offered()

    character["form"] = "robot"
    assert offered()

    character["health"] = 100
    assert not offered()


def test_the_phoenix_amulet_can_bring_back_a_ghost(
    character: Character, monkeypatch: pytest.MonkeyPatch
) -> None:
    ghost = next(c for c in engine.DEATH_COMEBACK if c[1].get("form") == "ghost")
    monkeypatch.setattr("engine.phoenix_amulet.DEATH_COMEBACK", [ghost])
    database.set_character(alive=0, health=0, cause_of_death="Tripped", flags=[PHOENIX_FLAG])

    assert engine.cheat_death(database.get_character())

    risen = database.get_character()
    assert risen["alive"]
    assert risen["form"] == "ghost"
    assert "was_ghost" in risen["flags"]
