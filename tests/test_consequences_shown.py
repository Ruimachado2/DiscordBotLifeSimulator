"""What players are told about their choices: why an event happens, what decided a roll, and the turning points."""

import database
import engine
from engine.types import Character, Event


def story_event(event_id: str) -> Event:
    event = engine.get_event(event_id)
    assert event is not None
    return event


def test_an_event_out_of_the_blue_has_no_cause(character: Character) -> None:
    plain = next(e for e in engine.EVENTS if not e.get("conditions"))

    assert engine.event_cause(plain, character) is None
    assert engine.because_text(None) is None


def test_a_booked_event_names_the_choice_that_booked_it(character: Character) -> None:
    first = next(
        e
        for e in engine.EVENTS
        if e["options"][0].get("followup")
        and not e.get("conditions")
        and not e["options"][0].get("conditions")
        and "money" not in e["options"][0]["effects"]
    )
    option = first["options"][0]
    now = database.get_character()
    engine.play_day(first, 0, roll=20, omen=None)
    later = story_event(option["followup"]["event"])
    database.set_character(day=now["day"] + option["followup"]["in_days"])
    cause = engine.event_cause(later, database.get_character())

    assert cause is not None
    assert (cause["day"], cause["option_label"]) == (now["day"], option["label"])
    assert option["label"] in (engine.because_text(cause) or "")


def test_something_on_their_mind_links_back_to_the_day(character: Character) -> None:
    card = story_event("mind_what_if")
    report = engine.play_day(engine.EVENTS[0], 0, roll=10, omen=None)
    report["scheduled"].append((card["id"], character["day"] + 1))
    engine.record_aftermath_causes(report)
    database.schedule_event(card["id"], character["day"] + 1)
    database.set_character(day=character["day"] + 1)

    assert engine.event_cause(card, database.get_character()) is not None


def test_a_lost_flag_forgets_its_cause(character: Character) -> None:
    database.set_cause("flag:famous", 3, "x", "The Show", "Sing", "channel")
    database.drop_cause("flag:famous")

    assert "flag:famous" not in database.get_causes()


def test_a_new_life_forgets_every_cause(character: Character) -> None:
    database.set_cause("flag:famous", 3, "x", "The Show", "Sing", "channel")
    database.add_link(5, "y", "The Fans", 3, "The Show", "Sing")
    engine.new_life(inherit=False)

    assert database.get_causes() == {}
    assert database.get_links() == []


def test_the_modifier_that_made_the_difference_is_named(character: Character) -> None:
    option = engine.EVENTS[0]["options"][0].copy()
    option.update(checks={}, difficulty="normal")
    needed = engine.TOTAL_TO_GET_MILD_SUCCESS

    won = engine.resolve_option(
        option, character, roll=needed - 1, extra_modifiers=[("A kind word", 2)]
    )
    lost = engine.resolve_option(option, character, roll=needed, extra_modifiers=[("Rain", -2)])
    easy = engine.resolve_option(
        option, character, roll=needed + 5, extra_modifiers=[("A kind word", 2)]
    )

    assert engine.deciding_modifier(won) == ("A kind word", 2)
    assert engine.deciding_modifier(lost) == ("Rain", -2)
    assert engine.deciding_modifier(easy) is None


def test_the_difficulty_is_never_what_decided(character: Character) -> None:
    option = engine.EVENTS[0]["options"][0].copy()
    option.update(checks={}, difficulty="easy")
    result = engine.resolve_option(option, character, roll=engine.TOTAL_TO_GET_MILD_SUCCESS - 1)

    assert result["level"] >= engine.MILD_SUCCESS
    assert engine.deciding_modifier(result) is None


def test_choices_with_consequences_are_the_turning_points(character: Character) -> None:
    database.set_cause("turn:3:got married", 3, "x", "The Pier", "Propose", "channel")
    database.add_link(9, "y", "The Honeymoon", 3, "The Pier", "Propose")

    [point] = engine.turning_points()

    assert point["day"] == 3
    assert point["came_of_it"] == ["got married", "The Honeymoon (day 9)"]
    assert "Propose" in engine.turning_points_text()


def test_the_poll_never_says_what_a_choice_may_lead_to(character: Character) -> None:
    option = next(
        o
        for event in engine.EVENTS
        for o in event["options"]
        if o.get("followup") and o.get("choice_sets") and not o.get("conditions")
    )

    assert engine.option_stakes(option) == []


def test_the_poll_says_which_choice_opened_an_option(character):
    option = next(
        o
        for event in engine.EVENTS
        for o in event["options"]
        if (o.get("conditions") or {}).get("flags") == ["item_gym"]
        or (o.get("conditions") or {}).get("flags") == ["saucer_pilot"]
    )
    flag = option["conditions"]["flags"][0]
    assert not any("The Start" in line for line in engine.option_stakes(option))

    database.set_cause(f"flag:{flag}", 3, "x", "The Start", "Go", "channel")
    assert "day 3, **The Start**: Go" in engine.option_stakes(option)[0]
