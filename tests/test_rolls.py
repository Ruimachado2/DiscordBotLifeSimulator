"""
The dice and the votes (engine/rolls.py, and the weighed poll winner in
engine/tokens.py): outcome levels, what a roll gives or takes, and who
wins a vote.
"""

import copy
import random
from collections import Counter

import pytest

import database
import engine
from engine.types import Character, Option

SUCCESSES = (engine.MILD_SUCCESS, engine.HIGH_SUCCESS, engine.CRITICAL_SUCCESS)


def make_option(**extra: object) -> Option:
    """A plain card option that makes the character happier on a success."""

    option: Option = {
        "label": "Try it",
        "description": "Have a go.",
        "effects": {"happiness": "+M"},
        "critical_failure": "Disaster.",
        "failure": "It goes badly.",
        "mild_failure": "Not quite.",
        "mild_success": "Sort of.",
        "success": "It works.",
        "critical_success": "Brilliant.",
    }
    option.update(extra)  # type: ignore[typeddict-item]
    return option


# Outcome levels


def test_natural_one_is_always_an_extreme_failure() -> None:
    for total in (-10, 1, 10, 25, 40):
        _, level = engine.calculate_outcome(1, total)
        assert level == engine.CRITICAL_FAILURE


def test_natural_twenty_is_always_an_extreme_success() -> None:
    for total in (-10, 5, 20, 40):
        _, level = engine.calculate_outcome(20, total)
        assert level == engine.CRITICAL_SUCCESS


@pytest.mark.parametrize(
    ("total", "level"),
    [
        (2, engine.HIGH_FAILURE),
        (6, engine.HIGH_FAILURE),
        (7, engine.MILD_FAILURE),
        (10, engine.MILD_FAILURE),
        (11, engine.MILD_SUCCESS),
        (14, engine.MILD_SUCCESS),
        (15, engine.HIGH_SUCCESS),
        (19, engine.HIGH_SUCCESS),
    ],
)
def test_outcome_level_boundaries(total: int, level: int) -> None:
    name, found = engine.calculate_outcome(10, total)
    assert found == level
    assert name == engine.OUTCOME_NAMES[level]


def test_only_a_natural_roll_can_be_a_critical() -> None:
    for roll in range(2, 20):
        for total in (-30, 0, 30, 60):
            _, level = engine.calculate_outcome(roll, total)
            assert level not in (engine.CRITICAL_FAILURE, engine.CRITICAL_SUCCESS)


def test_success_chance_matches_the_outcome_levels() -> None:
    """The odds shown on a poll agree with what the dice really do."""

    for modifier in range(-15, 16):
        wins = sum(
            1
            for roll in range(1, 21)
            if engine.calculate_outcome(roll, roll + modifier)[1] in SUCCESSES
        )
        assert engine.success_chance(modifier) == wins * 5


def test_success_chance_is_never_certain_either_way() -> None:
    assert engine.success_chance(-100) == 5
    assert engine.success_chance(100) == 95


# What an option does on each roll


def test_forced_roll_is_used(character: Character) -> None:
    result = engine.resolve_option(make_option(), character, roll=12)
    assert result["roll"] == 12
    assert result["total"] == 12 + result["modifier"]


def test_rewards_grow_with_the_outcome(character: Character) -> None:
    option = make_option()
    gains = [
        engine.resolve_option(option, character, roll=roll)["effects"].get("happiness", 0)
        for roll in (11, 15, 20)
    ]
    assert 0 < gains[0] < gains[1] < gains[2]


def test_failure_takes_rewards_away(character: Character) -> None:
    result = engine.resolve_option(make_option(), character, roll=1)
    assert result["level"] == engine.CRITICAL_FAILURE
    assert result["effects"].get("happiness", 0) < 0


def test_costs_always_happen(character: Character) -> None:
    option = make_option(effects={"happiness": "+M", "money": "-S"})
    cost = engine.resolve_option(option, character, roll=20)["costs"]["money"]

    for roll in range(1, 21):
        result = engine.resolve_option(option, character, roll=roll)
        assert result["effects"]["money"] == cost


def test_money_lost_is_taken_on_its_own_result_only(character: Character) -> None:
    option = make_option(money_lost={"critical_failure": "-S"})
    disaster = engine.resolve_option(option, character, roll=1)

    assert disaster["effects"]["money"] == engine.effect_amount("money", "-S", character)
    assert "money" not in engine.resolve_option(option, character, roll=20)["effects"]
    assert engine.money_cost(option, character) == 0


def test_money_gained_is_paid_on_its_own_result_only(character: Character) -> None:
    option = make_option(money_gained={"critical_success": "+S"})
    triumph = engine.resolve_option(option, character, roll=20)

    assert triumph["effects"]["money"] == engine.effect_amount("money", "+S", character)
    assert "money" not in engine.resolve_option(option, character, roll=1)["effects"]


def test_standing_moves_on_its_own_result_only(character: Character) -> None:
    option = make_option(standing={"failure": {"neighbours": "-2"}})

    assert engine.resolve_option(option, character, roll=2)["rep_changes"] == {"neighbours": "-2"}
    assert not engine.resolve_option(option, character, roll=1)["rep_changes"]
    assert not engine.resolve_option(option, character, roll=20)["rep_changes"]


def test_standing_adds_to_the_sets(character: Character) -> None:
    option = make_option(
        sets={"rep": {"neighbours": "+1"}}, standing={"critical_success": {"neighbours": "+2"}}
    )

    assert engine.resolve_option(option, character, roll=20)["rep_changes"]["neighbours"] == "+3"
    assert option["sets"] == {"rep": {"neighbours": "+1"}}


def test_frying_everyones_phones_upsets_the_neighbours(character: Character) -> None:
    event = engine.get_event("freak_static_shock")
    assert event
    option = next(o for o in event["options"] if o["label"] == "Use your power for good")

    result = engine.resolve_option(option, character, roll=2)

    assert int(result["rep_changes"]["neighbours"]) < 0


def test_one_result_can_move_two_factions(character: Character) -> None:
    event = engine.get_event("invent_garage_disaster")
    assert event
    option = next(o for o in event["options"] if o["label"].startswith("Switch it on"))

    changes = engine.resolve_option(option, character, roll=20)["rep_changes"]

    assert int(changes["neighbours"]) > 0
    assert int(changes["council"]) > 0


def test_the_geese_remember_a_speech(character: Character) -> None:
    event = engine.get_event("swim_goose_rematch")
    assert event
    option = next(o for o in event["options"] if o["label"].startswith("Concede"))

    insult = engine.resolve_option(option, character, roll=1)
    triumph = engine.resolve_option(option, character, roll=20)

    assert int(insult["rep_changes"]["geese"]) < 0
    assert int(triumph["rep_changes"]["geese"]) > 0


def test_the_card_checker_refuses_a_bad_standing() -> None:
    event = copy.deepcopy(engine.RAW_EVENTS["freak_static_shock"])
    event["options"][0]["standing"] = {"disaster": {"neighbors": "lots"}}

    problems = " ".join(engine.card_problems(event))

    assert "unknown result 'disaster'" in problems
    assert "unknown faction 'neighbors'" in problems


def test_hard_options_are_harder_and_pay_more(character: Character) -> None:
    normal = engine.resolve_option(make_option(), character, roll=15)
    hard = engine.resolve_option(make_option(difficulty="hard"), character, roll=15)

    assert hard["modifier"] < normal["modifier"]
    assert hard["level"] <= normal["level"]

    hard_win = engine.resolve_option(make_option(difficulty="hard"), character, roll=20)
    normal_win = engine.resolve_option(make_option(), character, roll=20)
    assert hard_win["effects"]["happiness"] > normal_win["effects"]["happiness"]


def test_deadly_only_on_a_natural_one(character: Character) -> None:
    option = make_option(deadly="Fell off a cliff")

    assert engine.resolve_option(option, character, roll=1)["deadly"] == "Fell off a cliff"
    for roll in range(2, 21):
        assert engine.resolve_option(option, character, roll=roll)["deadly"] is None


def test_narrative_matches_the_outcome(character: Character) -> None:
    option = make_option()

    assert engine.resolve_option(option, character, roll=20)["narrative"] == "Brilliant."
    assert engine.resolve_option(option, character, roll=1)["narrative"] == "Disaster."


def test_follow_up_depends_on_success(character: Character) -> None:
    option = make_option(
        followup={"event": "won", "in_days": 1},
        failure_followup={"event": "lost", "in_days": 1},
    )

    assert engine.resolve_option(option, character, roll=20)["followup"]["event"] == "won"
    assert engine.resolve_option(option, character, roll=1)["followup"]["event"] == "lost"


# Votes


def test_unanimous_vote_gets_the_bonus() -> None:
    voters = engine.VOTERS_TO_GET_UNANIMOUS_BONUS
    modifiers = engine.vote_modifiers({0: voters, 1: 0}, winner=0, streak=0)
    assert ("The community agrees", engine.UNANIMOUS_BONUS) in modifiers


def test_too_few_voters_for_the_unanimous_bonus() -> None:
    voters = engine.VOTERS_TO_GET_UNANIMOUS_BONUS - 1
    modifiers = engine.vote_modifiers({0: voters}, winner=0, streak=0)
    assert not any(amount == engine.UNANIMOUS_BONUS and "agrees" in r for r, amount in modifiers)


def test_close_split_is_torn() -> None:
    modifiers = engine.vote_modifiers({0: 5, 1: 5}, winner=0, streak=0)
    assert ("The community is torn", engine.TORN_PENALTY) in modifiers


def test_clear_majority_is_not_torn() -> None:
    modifiers = engine.vote_modifiers({0: 10, 1: 1}, winner=0, streak=0)
    assert modifiers == []


def test_turnout_streak_bonus_starts_at_streak_days() -> None:
    before = engine.vote_modifiers(
        {0: 10, 1: 1}, winner=0, streak=engine.STREAK_DAYS_TO_GET_BONUS - 1
    )
    after = engine.vote_modifiers({0: 10, 1: 1}, winner=0, streak=engine.STREAK_DAYS_TO_GET_BONUS)

    assert before == []
    assert after == [
        (f"Turnout streak ({engine.STREAK_DAYS_TO_GET_BONUS} days)", engine.STREAK_BONUS)
    ]


def test_most_votes_wins() -> None:
    assert engine.pick_winner({0: 1, 1: 4, 2: 2}) == (1, [1])


def test_ties_are_settled_at_random() -> None:
    random.seed(3)
    picks = Counter(engine.pick_winner({0: 3, 1: 3, 2: 1})[0] for _ in range(200))

    assert set(picks) == {0, 1}
    assert engine.pick_winner({0: 3, 1: 3, 2: 1})[1] == [0, 1]


def test_disliked_players_count_for_less(game: None) -> None:
    database.set_player(11, favour=engine.FAVOUR_TO_BE_DISLIKED)

    # One disliked vote against one ordinary vote: no tie, the ordinary one wins.
    winner, tied = engine.pick_poll_winner({11: 0, 13: 1})
    assert (winner, tied) == (1, [1])


def test_favoured_player_wins_a_tie(game: None) -> None:
    database.set_player(21, favour=engine.FAVOUR_TO_BE_FAVOURED)

    random.seed(5)
    for _ in range(30):
        winner, tied = engine.pick_poll_winner({20: 0, 21: 1})
        assert sorted(tied) == [0, 1]
        assert winner == 1
