"""Car and house trouble (spreading problems) and investing."""

import database
import engine
from engine.types import Character


def _flags(*flags: str) -> None:
    database.set_character(flags=list(flags))


def test_trouble_ends_when_the_car_has_gone(character: Character) -> None:
    _flags("disaster_car")

    assert engine.disasters_of(database.get_character()) == {}
    assert "disaster_car" not in database.get_character()["flags"]


def test_neglected_car_is_lost_for_good(character: Character) -> None:
    _flags("item_car", "disaster_car")

    for _ in range(100):
        engine.spread_disasters(database.get_character())

    flags = database.get_character()["flags"]
    assert "item_car" not in flags
    assert "disaster_car" not in flags


def test_house_trouble_needs_a_house_of_your_own(character: Character) -> None:
    _flags("home_owner", "disaster_damp", "disaster_roof")
    assert set(engine.disasters_of(database.get_character())) == {"damp", "roof"}


def test_money_goes_into_a_pot_and_comes_back_out(character: Character) -> None:
    stake = engine.POTS["savings"]["stake"]
    database.update_character({"money": -database.get_character()["money"]})
    _flags("invest_savings")
    engine.sync_investments()
    assert database.get_investments() == {"savings": stake}

    engine.update_investments()
    worth = database.get_investments()["savings"]
    assert worth > stake

    _flags("invest_savings", "cash_out_savings")
    assert engine.sync_investments()
    after = database.get_character()
    assert after["money"] == round(worth)
    assert database.get_investments() == {}
    assert not {"invest_savings", "cash_out_savings"} & set(after["flags"])


def test_a_pot_never_grows_without_limit(character: Character) -> None:
    _flags("invest_savings")

    for _ in range(2000):
        engine.update_investments()

    pot = engine.POTS["savings"]
    assert database.get_investments()["savings"] <= pot["stake"] * engine.MOST_TIMES_STAKE


def test_putting_money_in_costs_the_stake() -> None:
    card = engine.get_event("activity_invest")
    assert card is not None

    for option in card["options"]:
        flags = option.get("choice_sets", {}).get("flags", [])

        for flag in flags:
            if flag.startswith("invest_"):
                pot = engine.POTS[flag.removeprefix("invest_")]
                assert option["effects"]["money"] == -pot["stake"]
