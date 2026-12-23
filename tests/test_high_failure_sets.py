"""
A plain failure can leave something behind ("high_failure_sets") that a
mild failure or a natural 1 doesn't, like the rival moving in next door.
"""

import copy

import engine
from engine.types import Character, Option


def move_house() -> Option:
    event = copy.deepcopy(engine.RAW_EVENTS["cast_arch_nemesis"])
    return next(o for o in event["options"] if o["label"] == "Move house")


def test_each_outcome_adds_only_its_own_flag(character: Character) -> None:
    option = move_house()
    flags: dict[str, set[str]] = {}

    for roll in range(1, 21):
        result = engine.resolve_option(option, character, roll=roll)
        added = {f for f in result["flag_changes"] if f.startswith("rival_")}
        flags.setdefault(result["outcome"], set()).update(added)

    assert flags.pop(engine.OUTCOME_NAMES[engine.HIGH_FAILURE]) == {"rival_neighbour"}
    assert flags.pop(engine.OUTCOME_NAMES[engine.CRITICAL_FAILURE]) == {"rival_landlord"}
    assert not any(flags.values())
