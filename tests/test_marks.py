"""Lasting marks: choices that keep pushing a stat move where it settles."""

import database
import engine
from engine.data.marks import (
    MARK_SHIFT,
    MARK_SHIFT_MAX,
    MARK_SHIFT_MAX_HARMFUL,
)
from engine.data.marks import POINTS_TO_GET_MARK as NEEDED


def push(stat: str, change: int) -> list[str]:
    before = database.get_character()
    database.update_character({stat: change})
    return engine.note_marks(before, database.get_character())


def test_small_pushes_add_up_to_a_mark(character):
    assert push("fitness", NEEDED["fitness"] - 1) == []
    assert push("fitness", 1)
    assert engine.mark_shifts() == {"fitness": MARK_SHIFT}


def test_opposite_choices_cancel_out(character):
    push("social", NEEDED["social"] - 1)
    push("social", -(NEEDED["social"] - 1))
    assert push("social", 1) == []
    assert engine.mark_shifts() == {}


def test_a_mark_only_goes_so_far(character):
    for _ in range(20):
        database.set_character(happiness=0)
        push("happiness", NEEDED["happiness"])

    assert engine.mark_shifts() == {"happiness": MARK_SHIFT_MAX}


def test_drift_settles_at_the_marked_level(character):
    def recovery() -> int:
        database.set_character(happiness=10)
        lines = dict(engine.daily_upkeep(database.get_character()))
        return lines["Everyday life (stats settle back)"]["happiness"]

    unmarked = recovery()
    for _ in range(4):
        database.set_character(happiness=50)
        push("happiness", NEEDED["happiness"])

    assert recovery() > unmarked


def test_a_quiet_stretch_marks_downwards(character):
    news = []
    for _ in range(100):
        news += engine.fade_marks(database.get_character())

    assert news
    assert engine.mark_shifts()["happiness"] < 0


def test_a_new_life_starts_unmarked(character):
    push("stress", NEEDED["stress"])
    database.reset_game()
    assert engine.mark_shifts() == {}


def test_a_harmful_mark_stays_small(character):
    for _ in range(20):
        database.set_character(stress=0, happiness=100)
        push("stress", NEEDED["stress"])
        push("happiness", -NEEDED["happiness"])

    assert engine.mark_shifts() == {
        "stress": MARK_SHIFT_MAX_HARMFUL,
        "happiness": -MARK_SHIFT_MAX_HARMFUL,
    }
