"""The census goose as a lodger (events/goose_lodger/)."""

import engine
from engine.data.traits import TRAITS

FLAG = "goose_lodger"


def lodger_cards() -> list:
    return [card for card in engine.RAW_EVENTS.values() if card["category"] == FLAG]


def test_a_failed_tea_invitation_moves_the_goose_in() -> None:
    options = engine.RAW_EVENTS["admin_census_goose"]["options"]
    tea = next(o for o in options if o["key"] == "invite_it_in_for_tea")

    assert tea["failure_sets"]["flags"] == [FLAG]
    assert FLAG not in tea.get("sets", {}).get("flags", [])


def test_the_lodger_costs_money_every_day_and_is_not_a_pet() -> None:
    assert TRAITS[FLAG]["daily"]["money"] < 0
    assert all("pets" not in o.get("sets", {}) for card in lodger_cards() for o in card["options"])


def test_its_cards_need_the_lodger_and_one_can_always_get_rid_of_it() -> None:
    assert lodger_cards()
    assert all(card["conditions"]["flags"] == [FLAG] for card in lodger_cards())

    notice = engine.RAW_EVENTS["goose_lodger_notice"]["options"]
    assert any(o.get("sets", {}).get("flags") == [f"-{FLAG}"] for o in notice)
