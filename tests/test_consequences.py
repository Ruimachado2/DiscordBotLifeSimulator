"""
Choices that leave something behind: a hunter after an ignored debt, a
degree record, a pet from a perfect result, a fear conquered somewhere new.
"""

import copy

import engine
from engine.data.constants import CRITICAL_SUCCESS, HIGH_SUCCESS, MILD_FAILURE
from engine.data.wishes import FEARS
from engine.types import Character, DayReport, Event, Option


def option(event_id: str, label: str) -> Option:
    event: Event = copy.deepcopy(engine.RAW_EVENTS[event_id])
    return next(o for o in event["options"] if o["label"] == label)


def test_every_hunter_has_an_ambush_that_clears_their_flag() -> None:
    for hunter in engine.HUNTERS:
        cards = engine.ambush_cards(hunter)
        assert cards, hunter
        assert any(
            f"-wanted_{hunter}" in o.get("sets", {}).get("flags", [])
            for card in cards
            for o in card["options"]
        ), hunter


def test_ignoring_an_eviction_notice_and_failing_makes_the_bailiffs_hunt(
    character: Character,
) -> None:
    ignore = option("eviction", "Ignore it and hope for the best")

    failed = engine.resolve_option(ignore, character, roll=1)

    assert "wanted_bailiffs" in failed["flag_changes"]


def test_running_from_the_librarians_works_but_they_keep_looking(character: Character) -> None:
    run = option("college_library_fine", "Run away and hide")

    escaped = engine.resolve_option(run, character, roll=20)

    assert "wanted_librarians" in escaped["flag_changes"]


def test_a_perfect_run_at_the_boulder_keeps_the_idol(character: Character) -> None:
    talk = option("chase_idol_boulder_2", "Talk to the giant rock")

    perfect = engine.resolve_option(talk, character, roll=20)
    good = engine.resolve_option(talk, character, roll=17)

    assert "item_golden_idol" in perfect["flag_changes"]
    assert "item_golden_idol" not in good["flag_changes"]


def test_the_debt_relief_order_is_only_offered_once(character: Character) -> None:
    order = option("debt_advice", "Apply for a debt relief order")

    assert order["conditions"] == {"flags": ["-debt_relief_order"]}
    assert "debt_relief_order" in engine.resolve_option(order, character, roll=20)["flag_changes"]


def test_getting_through_deaths_door_conquers_the_fear_of_hospitals(
    character: Character,
) -> None:
    def report(level: int) -> DayReport:
        return {  # type: ignore[typeddict-item]
            "event": {"id": "deaths_door", "category": "crisis"},
            "result": {"level": level},
        }

    conquered = FEARS["hospitals"]["conquered"]

    assert conquered(report(HIGH_SUCCESS))
    assert conquered(report(CRITICAL_SUCCESS))
    assert not conquered(report(MILD_FAILURE))


def test_debts_bring_the_arrears_ambush_and_the_mural_brings_its_own(
    character: Character,
) -> None:
    mural = engine.RAW_EVENTS["ambush_bailiffs"]
    arrears = engine.RAW_EVENTS["ambush_bailiffs_rent"]

    assert not engine.meets_conditions(mural.get("conditions"), character)
    assert engine.meets_conditions(arrears.get("conditions"), character)
