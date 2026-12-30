"""University: every student gets a graduation, and only one."""

import database
import engine


def graduations():
    return [day for card, day in database.get_scheduled() if card == engine.GRADUATION_CARD]


def test_a_student_has_graduation_booked_once(character):
    character.update(age=18, flags=["student"], day=40)

    engine.update_university(character)
    engine.update_university(character)

    assert graduations() == [40 + engine.UNIVERSITY_DAYS]


def test_a_grown_up_stuck_at_university_is_let_go_next_day(character):
    character.update(age=47, flags=["student"], day=300)

    engine.update_university(character)

    assert graduations() == [301]
    card = engine.get_event(engine.GRADUATION_CARD)
    assert engine.can_happen(card, character, set())


def test_nobody_else_gets_a_graduation(character):
    character.update(age=18, flags=[])

    assert engine.update_university(character) is None
    assert not graduations()
