"""The core factions keep turning up: their share of the draw (event_draw.py)."""

import engine
from engine.event_draw import faction_shares, keep_factions_around
from engine.factions import faction_of, outcome_rep
from events import EVENTS

CORE = [key for key, faction in engine.FACTIONS.items() if "draw_share" in faction]


def one_card_of(faction: str | None) -> dict:
    return next(e for e in EVENTS if faction_of(e) == faction)


def share_of(events, weights, faction):
    return sum(w for e, w in zip(events, weights, strict=True) if faction_of(e) == faction) / sum(
        weights
    )


def test_core_factions():
    assert set(CORE) == {"neighbours", "council", "geese", "cult"}


def test_a_rare_faction_is_raised_to_its_share(character):
    shares = faction_shares(character)
    events = [one_card_of(None)] + [one_card_of(key) for key in CORE]
    weights = keep_factions_around(events, [1000.0] + [1.0] * len(CORE), shares)

    for key in CORE:
        assert abs(share_of(events, weights, key) - shares[key]) < 1e-9


def test_a_common_faction_is_left_alone(character):
    events = [one_card_of(None), one_card_of("geese")]
    assert keep_factions_around(events, [1.0, 9.0], faction_shares(character)) == [1.0, 9.0]


def test_a_llama_follower_meets_the_cult_more(character):
    cult = engine.FACTIONS["cult"]
    assert faction_shares(character)["cult"] == cult["draw_share"]

    character["flags"] = ["llama_follower"]
    assert faction_shares(character)["cult"] == cult["involved_share"] > cult["draw_share"]


def test_mild_results_leave_core_standing_alone():
    for level in (engine.MILD_FAILURE, engine.MILD_SUCCESS):
        assert outcome_rep(level, core=True) == 0
        assert outcome_rep(level) != 0
