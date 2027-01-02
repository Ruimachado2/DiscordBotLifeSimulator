"""
A natural 1 can leave lasting changes ("critical_failure_sets"), like
the Curfew Tribunal's grounding until thirty.
"""

import copy

import engine
from engine.types import Character, Event, Option


def option(event_id: str, label: str) -> Option:
    event: Event = copy.deepcopy(engine.RAW_EVENTS[event_id])
    return next(o for o in event["options"] if o["label"] == label)


def test_a_natural_1_only_adds_its_critical_failure_sets(character: Character) -> None:
    settle = option("rebel_dog_lawyer", "Make a deal with them")

    worst = engine.resolve_option(settle, character, roll=1)
    bad = engine.resolve_option(settle, character, roll=2)

    assert worst["rep_changes"]["appliances"].startswith("-")
    assert not bad["rep_changes"]


def test_grounded_until_thirty_skips_the_years_and_empties_the_tank(
    character: Character,
) -> None:
    represent = option("rebel_dog_lawyer", "Represent yourself")

    worst = engine.resolve_option(represent, character, roll=1)

    assert worst["sets"]["age"] == 30
    for stat in ("happiness", "social", "fitness"):
        assert character[stat] + worst["effects"][stat] == 0  # type: ignore[literal-required]
