"""What the character is known for comes from what's picked, not from the dice."""

import database
import engine
from engine.conduct import conduct_modifiers, note_conduct
from engine.data.conduct import CONDUCT_TO_BE_KNOWN
from engine.types import Character, Option


def option(mark: str) -> Option:
    return next(o for event in engine.EVENTS for o in event["options"] if o.get("conduct") == mark)


def pick(mark: str, times: int) -> Character:
    for _ in range(times):
        note_conduct(option(mark), database.get_character())

    return database.get_character()


def test_enough_of_one_kind_earns_the_name(character: Character) -> None:
    assert "known_kind" not in pick("kind", CONDUCT_TO_BE_KNOWN - 1)["flags"]
    known = pick("kind", 1)

    assert "known_kind" in known["flags"]
    ((_, helps),) = conduct_modifiers(option("kind"), known)
    ((_, hinders),) = conduct_modifiers(option("selfish"), known)
    assert helps > 0 > hinders


def test_the_opposite_undoes_it(character: Character) -> None:
    pick("honest", CONDUCT_TO_BE_KNOWN)
    assert "known_honest" not in pick("shifty", CONDUCT_TO_BE_KNOWN)["flags"]
    assert "known_shifty" in pick("shifty", CONDUCT_TO_BE_KNOWN)["flags"]


def test_it_counts_whatever_the_roll(character: Character) -> None:
    event = next(e for e in engine.EVENTS if e["id"] == "food_burnt_popcorn")
    index = next(i for i, o in enumerate(event["options"]) if o.get("conduct") == "honest")
    report = engine.play_day(event, index, roll=2, omen=None)

    assert report["conduct_news"] and database.get_conduct() == {"honesty": 1}
