"""
Gary the reporter stays only on a mild success at admitting the lie, and
the diary reporters cards move the neighbours' standing.
"""

import copy

import engine
from engine.types import Character, Option


def reporters_option(label: str) -> Option:
    event = copy.deepcopy(engine.RAW_EVENTS["rebel_diary_reporters"])
    return next(o for o in event["options"] if o["label"] == label)


def test_gary_stays_only_on_a_mild_success(character: Character) -> None:
    option = reporters_option("Admit it was a lie")

    for roll in range(1, 21):
        result = engine.resolve_option(option, character, roll=roll)
        mild = result["outcome"] == engine.OUTCOME_NAMES[engine.MILD_SUCCESS]
        assert ("reporter" in result["cast_changes"]) == mild


def test_neighbours_judge_the_lie(character: Character) -> None:
    admit = reporters_option("Admit it was a lie")
    play = reporters_option("Play the part")

    assert engine.resolve_option(admit, character, roll=1)["rep_changes"]["neighbours"] == "-2"
    assert engine.resolve_option(play, character, roll=1)["rep_changes"]["neighbours"] == "-2"
    assert engine.resolve_option(play, character, roll=20)["rep_changes"]["neighbours"] == "+2"
