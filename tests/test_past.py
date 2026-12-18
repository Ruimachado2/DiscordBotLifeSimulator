"""
Conditions that look back at what happened earlier in the life
("happened" and "not_happened"), and the option keys they use.
"""

import database
import engine
import events
from engine.types import Character

CARD = "heist_the_offer"


def play(day: int, option_key: str | None, outcome: str, event_id: str = CARD) -> None:
    """Put one past decision in the history, as play_day() would."""

    database.save_history(day, event_id, "Title", "Label", 1, 10, outcome, option_key=option_key)


def met(rule: dict[str, object], character: Character) -> bool:
    return engine.meets_conditions(rule, character)


def test_an_option_key_comes_from_its_label() -> None:
    keys = [option["key"] for option in events.get_event(CARD)["options"]]

    assert keys == ["sign_up", "demand_a_bigger_cut", "politely_say_no", "tip_off_the_police"]


def test_a_missing_event_has_not_happened(character: Character) -> None:
    assert not met({"happened": [{"event": CARD}]}, character)
    assert met({"not_happened": [{"event": CARD}]}, character)


def test_an_event_that_happened_is_found(character: Character) -> None:
    play(1, "sign_up", "High success")

    assert met({"happened": [{"event": CARD}]}, character)
    assert not met({"not_happened": [{"event": CARD}]}, character)


def test_the_option_picked_matters(character: Character) -> None:
    play(1, "sign_up", "High success")

    assert met({"happened": [{"event": CARD, "option": "sign_up"}]}, character)
    assert not met({"happened": [{"event": CARD, "option": "politely_say_no"}]}, character)


def test_outcome_groups(character: Character) -> None:
    play(1, "sign_up", "Mild success")

    assert met({"happened": {"event": CARD, "outcome": "win"}}, character)
    assert met({"happened": {"event": CARD, "outcome": "mild_success"}}, character)
    assert met({"happened": {"event": CARD, "outcome": ["loss", "mild_success"]}}, character)
    assert not met({"happened": {"event": CARD, "outcome": "big_win"}}, character)
    assert not met({"happened": {"event": CARD, "outcome": "loss"}}, character)


def test_every_entry_of_a_rule_must_hold(character: Character) -> None:
    play(1, "sign_up", "High success")

    both = [{"event": CARD}, {"event": "heist_the_crew"}]

    assert not met({"happened": both}, character)
    play(2, "recruit_the_judge_s_nephew", "High success", "heist_the_crew")
    assert met({"happened": both}, character)


def test_within_days_ignores_old_events(character: Character) -> None:
    play(1, "sign_up", "High success")
    character["day"] = 3

    assert met({"happened": [{"event": CARD, "within_days": 5}]}, character)
    character["day"] = 20
    assert not met({"happened": [{"event": CARD, "within_days": 5}]}, character)


def test_a_new_life_forgets_the_past(character: Character) -> None:
    play(1, "sign_up", "High success")
    engine.new_life(inherit=False)

    assert not met({"happened": [{"event": CARD}]}, database.get_character())


def test_the_checker_refuses_unknown_events_options_and_outcomes() -> None:
    problems = engine.past_rule_problems(
        "x",
        [
            {"event": "no_such_card"},
            {"event": CARD, "option": "no_such_option"},
            {"event": CARD, "outcome": "triumph"},
            {"event": CARD, "colour": "red"},
        ],
    )

    assert len(problems) == 4
    assert "unknown event 'no_such_card'" in problems[0]
    assert "no_such_option" in problems[1]
    assert "triumph" in problems[2]
    assert "colour" in problems[3]


def test_the_checker_accepts_a_good_rule() -> None:
    rule = [{"event": CARD, "option": "sign_up", "outcome": "win", "within_days": 3}]

    assert engine.past_rule_problems("x", rule) == []


def test_the_card_checker_reads_conditions_and_option_keys() -> None:
    from engine.cards import card_problems

    card = copy_card()
    card["conditions"] = {"happened": [{"event": "no_such_card"}]}
    card["options"][1]["key"] = card["options"][0]["key"]

    problems = card_problems(card)

    assert any("unknown event 'no_such_card'" in problem for problem in problems)
    assert any("two options have the key" in problem for problem in problems)


def copy_card() -> "engine.types.Event":
    import copy

    return copy.deepcopy(engine.RAW_EVENTS[CARD])
