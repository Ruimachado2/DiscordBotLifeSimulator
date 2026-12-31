"""
What came of what. The game remembers which choice gave the character
each flag, opinion, standing and booked event ("causes"), so it can say:

- when drawing the day's event, which ones follow from the past, so
  they're likelier (follows_from_past(), event_draw.py);
- on a poll, under each option, which earlier choice opened it and
  whether it can matter after today (option_stakes());
- on a poll, which earlier choice today's event follows from
  (event_cause());
- on a result, that it will matter later (memory_hint(), without
  saying how) and which modifier made the difference (deciding_text());
- at the end of a life, which choices shaped it (turning_points()).

The causes and links are in the database (database/consequences.py) and
are forgotten when a new life starts. The words are in
data/consequences.py.
"""

from collections import defaultdict
from collections.abc import Container, Iterable, Mapping
from typing import Any, cast

import database
from events import EVENTS

from .chains import follows_option
from .conditional_stats import has_job
from .data.consequences import (
    BOOKED_HINT,
    CONSEQUENCES_SHOWN,
    LIFE_TURNS,
    MAY_MATTER_HINT,
    ORDINARY_FLAGS,
    PICKED_BY,
    REMEMBERED_HINT,
    SCORE_PER_BIG_CHANGE,
    SCORE_PER_LATER_EVENT,
    SCORE_PER_NATURAL_20_OR_1,
    STICKS_HINT,
    TURNING_POINTS_SHOWN,
)
from .data.constants import UNIVERSITY_EVENT_ID
from .data.emojis import EMOJI
from .data.forms import FORMS
from .data.past import OUTCOME_WORDS
from .data.places import HOME, PLACES
from .echoes import echoed_day
from .rolls import deciding_modifier
from .types import Cause, Character, DayReport, Event, MenuReport, Option, Row, TurningPoint
from .wager import breaks_wager
from .wanted import WANTED_PREFIX

# Every option field that can leave a flag behind.
SETS_FIELDS = (
    "sets",
    "failure_sets",
    "critical_success_sets",
    "mild_success_sets",
    "high_failure_sets",
    "critical_failure_sets",
)

FATE_MARK = " (fate)"  # added to the option's label in the history


# -----------------------------------
# WHAT AN EVENT FOLLOWS FROM
# -----------------------------------


def _as_list(rule: Any) -> list[Any]:
    return [rule] if isinstance(rule, dict) else list(rule or [])


def _outcomes(entry: Mapping[str, Any]) -> list[str] | None:
    """The saved outcome names a "happened" entry asks for, or None for any."""

    if "outcome" not in entry:
        return None

    words = _as_list([entry["outcome"]] if isinstance(entry["outcome"], str) else entry["outcome"])
    return [name for word in words for name in OUTCOME_WORDS[word]]


def _direction(limits: Any) -> str:
    """ "+" when a condition asks for a good opinion or standing, "-" for a bad one."""

    if isinstance(limits, dict):
        if limits.get("min", 0) > 0:
            return "+"
        if limits.get("max", 0) < 0:
            return "-"

    return ""


def _causes_needed(event: Event) -> list[str]:
    """The causes that could explain this event, the most telling first."""

    needed = [f"flag:{WANTED_PREFIX}{event['ambush']}"] if "ambush" in event else []
    return needed + _causes_of(event.get("conditions") or {})


def _causes_of(conditions: Any) -> list[str]:
    """The causes that could explain why these conditions hold."""

    needed = [
        f"flag:{flag}"
        for flag in conditions.get("flags", [])
        if not flag.startswith("-") and flag not in ORDINARY_FLAGS
    ]

    for role, rule in conditions.get("cast", {}).items():
        if rule != "unmet":
            direction = _direction(rule)
            needed += [f"cast{direction}:{role}"] if direction else []
            needed.append(f"cast:{role}")

    for faction, limits in conditions.get("rep", {}).items():
        if direction := _direction(limits):
            needed.append(f"rep{direction}:{faction}")

    return needed


# Worked out once: the cards don't change while the game runs.
_CAUSES_NEEDED = {event["id"]: _causes_needed(event) for event in EVENTS}


def follows_from_past(event: Event, causes: Container[str]) -> bool:
    """
    Would this event, which can happen today, follow from an earlier
    choice? The quick version of event_cause(), for weighing many events.
    """

    if event.get("echo"):
        return True

    return bool((event.get("conditions") or {}).get("happened")) or any(
        cause in causes for cause in _CAUSES_NEEDED[event["id"]]
    )


_CAN_WAIT = frozenset(event["id"] for event in EVENTS if event.get("can_wait"))


def quiet_days(character: Character) -> int:
    """
    Days since the last event that followed from an earlier choice (or since
    the life began). Cards that can wait (everyday sequels) don't count:
    they're so common that bigger consequences, like a partner asking about
    a baby, would hardly ever be due.
    """

    days = [day for day, event_id in database.get_link_days() if event_id not in _CAN_WAIT]
    return character["day"] - max(days, default=1)


def event_cause(event: Event, character: Character) -> Cause | None:
    """The earlier choice today's event follows from, or None if it came out of the blue."""

    if row := echoed_day(event, character):
        return {
            "day": row["day"],
            "event_title": row["event_title"],
            "option_label": row["chosen_option"],
            "picked_by": "channel",
        }

    causes = database.get_causes()
    booked = causes.get(f"event:{event['id']}")

    if booked and any(
        event_id == event["id"] and day <= character["day"]
        for event_id, day in database.get_scheduled()
    ):
        return _cause(booked)

    if happened := _past_cause(event.get("conditions")):
        return happened

    for name in _CAUSES_NEEDED.get(event["id"], []):
        if name in causes:
            return _cause(causes[name])

    return None


def _past_cause(conditions: Any) -> Cause | None:
    """The earlier day that a "happened" condition looks back at."""

    for entry in _as_list((conditions or {}).get("happened")):
        row = database.last_time(entry["event"], entry.get("option"), _outcomes(entry))

        if row:
            label = row["chosen_option"]
            return {
                "day": row["day"],
                "event_title": row["event_title"],
                "option_label": label.removesuffix(FATE_MARK),
                "picked_by": "fate" if label.endswith(FATE_MARK) else "channel",
            }

    return None


# -----------------------------------
# WHAT AN OPTION OWES, AND WHAT IT MAY LEAD TO
# -----------------------------------


def option_stakes(option: Option) -> list[str]:
    """
    For the poll, before anyone votes: which earlier choice opened this
    option, and whether picking it can matter after today.
    """

    lines = []
    conditions = option.get("conditions")

    if breaks_wager(option, database.get_character()):
        lines.append(f"{EMOJI.WAGER} **Picking this loses the wager**")

    if conditions:
        causes = database.get_causes()
        opened = _past_cause(conditions) or next(
            (_cause(causes[name]) for name in _causes_of(conditions) if name in causes), None
        )

        if opened:
            lines.append(
                f"{EMOJI.OPENED} Only possible because of day {opened['day']}, "
                f"**{opened['event_title']}**: {opened['option_label']}"
            )

    if option.get("choice_sets") or option.get("conduct"):
        lines.append(f"{EMOJI.STICKS} {STICKS_HINT}")
    elif _may_matter_later(option):
        lines.append(f"{EMOJI.MATTERS_LATER} {MAY_MATTER_HINT}")

    return lines


def _may_matter_later(option: Option) -> bool:
    """Can some result of this option book something, or be looked back at by a later card?"""

    if option.get("followup") or option.get("failure_followup"):
        return True

    event_id = option.get("event_id", "")
    flags = [
        flag
        for field in SETS_FIELDS
        for flag in cast(dict[str, Any], option.get(field) or {}).get("flags", [])
    ]

    return (
        any(flag in _FLAGS_USED_LATER for flag in flags)
        or any(
            entry.get("option") in (None, option.get("key"))
            for entry in _PAST_USED_LATER.get(event_id, [])
        )
        or follows_option(event_id, option.get("key"))
    )


def _cause(row: Row) -> Cause:
    return cast(
        Cause, {key: row[key] for key in ("day", "event_title", "option_label", "picked_by")}
    )


def because_text(cause: Cause | None) -> str | None:
    """Why today's event is happening, for the poll."""

    if cause is None:
        return None

    return (
        f"On day {cause['day']}, in **{cause['event_title']}**, "
        f"{PICKED_BY[cause['picked_by']]} **{cause['option_label']}**."
    )


# -----------------------------------
# REMEMBERING
# -----------------------------------


def _life_turns(before: Character, after: Character) -> list[str]:
    """The big changes between two moments of a life, in words."""

    turns = []

    for field in ("partner", "living"):
        old, new = cast(Row, before)[field], cast(Row, after)[field]
        # Dating to married to single are all turns; nothing changed is not.
        if old != new and (field, new) in LIFE_TURNS:
            turns.append(LIFE_TURNS[field, new])

    if after["children"] > before["children"]:
        turns.append("had a baby" if after["children"] - before["children"] == 1 else "had babies")

    if has_job(after) != has_job(before):
        turns.append("got a job" if has_job(after) else "stopped working")

    if after["form"] != before["form"]:
        turns.append(f"became {FORMS[after['form']]['name'].lower()}")

    if after["place"] != before["place"]:
        turns.append(
            "came home"
            if after["place"] == HOME
            else f"went away: {PLACES[after['place']]['name']}"
        )

    return turns


def _record(
    report: DayReport | MenuReport,
    event_id: str,
    title: str,
    label: str,
    picked_by: str,
    after: Character,
) -> None:
    """Save this choice as the cause of everything it brought about."""

    before = report["character_before"]
    day = before["day"]
    brought = []

    for change in report["flag_changes"]:
        if change.startswith("-"):
            database.drop_cause(f"flag:{change[1:]}")
        elif change not in before["flags"]:
            brought.append(f"flag:{change}")

    for role, old, new in cast(
        list[tuple[str, int | None, int | None]], report.get("cast_changes", [])
    ):
        if new is not None:
            brought += [f"cast:{role}"] if old is None else []
            if new != (old or 0):
                brought.append(f"cast{'+' if new > (old or 0) else '-'}:{role}")

    for faction, old_standing, new_standing in report["rep_changes"]:
        brought.append(f"rep{'+' if new_standing > old_standing else '-'}:{faction}")

    brought += [f"event:{booked}" for booked, _ in report["scheduled"]]
    brought += [f"turn:{day}:{turn}" for turn in _life_turns(before, after)]

    for cause in brought:
        database.set_cause(cause, day, event_id, title, label, picked_by)


def record_day_causes(report: DayReport) -> None:
    """Remember what today's choice brought about."""

    option = report["option"]
    assert option is not None  # only called once an option was played
    picked_by = "fate" if report["fate"] else "chance" if report["no_vote"] else "channel"
    event = report["event"]
    _record(
        report, event["id"], event["title"], option["label"], picked_by, database.get_character()
    )


def record_menu_causes(report: MenuReport) -> None:
    """Remember what a choice in the shop or activity menu brought about."""

    choice = report["choice"]
    title = "The shop" if report["kind"] == "shop" else "An activity"
    _record(
        report, choice["event_id"], title, choice["label"], "channel", report["character_after"]
    )


def note_link(report: DayReport) -> None:
    """Record that today's event followed from an earlier choice, for the life story."""

    cause = report["because"]

    if cause:
        event = report["event"]
        database.drop_cause(f"event:{event['id']}")
        database.add_link(
            report["character_before"]["day"],
            event["id"],
            event["title"],
            cause["day"],
            cause["event_title"],
            cause["option_label"],
        )


# -----------------------------------
# HINTS ON A RESULT
# -----------------------------------


def _later_uses() -> tuple[set[str], dict[str, list[dict[str, Any]]]]:
    """
    Everything a later card looks back at: the flags cards need, and the
    "happened" entries by event. Found once, when the cards load.
    """

    flags: set[str] = set()
    past: dict[str, list[dict[str, Any]]] = defaultdict(list)

    def look(conditions: Any) -> None:
        conditions = conditions or {}
        flags.update(f for f in conditions.get("flags", []) if not f.startswith("-"))

        for field in ("happened", "not_happened"):
            for entry in _as_list(conditions.get(field)):
                past[entry["event"]].append(entry)

    for event in EVENTS:
        look(event.get("conditions"))

        for option in event["options"]:
            look(option.get("conditions"))

            for variant in option.get("text_variants", []):
                look(variant["conditions"])

    return flags - ORDINARY_FLAGS, past


_FLAGS_USED_LATER, _PAST_USED_LATER = _later_uses()


def memory_hint(report: DayReport) -> str | None:
    """
    A spoiler-free line for a result that will matter later: something is
    booked, or a later card looks back at it. None if nothing does.
    """

    option, result = report["option"], report["result"]

    if option is None or result is None or report["died"]:
        return None

    if any(event_id != UNIVERSITY_EVENT_ID for event_id, _ in report["scheduled"]):
        return BOOKED_HINT

    had = report["character_before"]["flags"]

    if any(flag in _FLAGS_USED_LATER and flag not in had for flag in report["flag_changes"]):
        return REMEMBERED_HINT

    for entry in _PAST_USED_LATER.get(report["event"]["id"], []):
        outcomes = _outcomes(entry)

        if entry.get("option") in (None, option.get("key")) and (
            outcomes is None or result["outcome"] in outcomes
        ):
            return REMEMBERED_HINT

    return None


def deciding_text(report: DayReport) -> str | None:
    """What tipped the roll, for the results (None if the dice alone decided)."""

    result = report["result"]

    # The truth decided, not a modifier (town_stories.py).
    if "answer" in (report["option"] or {}):
        return None

    decided = deciding_modifier(result) if result else None

    if decided is None:
        return None

    reason, amount = decided

    if amount > 0:
        return f"Without **{reason}** ({amount:+d}), this would have failed."

    return f"Without **{reason}** ({amount:+d}), this would have worked."


# -----------------------------------
# THE TURNING POINTS OF A LIFE
# -----------------------------------


def _unique(items: Iterable[str]) -> list[str]:
    return list(dict.fromkeys(items))


def turning_points() -> list[TurningPoint]:
    """
    The choices that shaped this life the most, oldest first: the ones
    later events followed from, big changes, and natural 20s and 1s.
    """

    scores: dict[tuple[int, str, str], int] = defaultdict(int)
    came_of_it: dict[tuple[int, str, str], list[str]] = defaultdict(list)

    for cause, row in database.get_causes().items():
        if cause.startswith("turn:"):
            choice = (row["day"], row["event_title"], row["option_label"])
            scores[choice] += SCORE_PER_BIG_CHANGE
            came_of_it[choice].append(cause.split(":", 2)[2])

    for link in database.get_links():
        choice = (link["cause_day"], link["cause_title"], link["cause_option"])
        scores[choice] += SCORE_PER_LATER_EVENT
        came_of_it[choice].append(f"{link['event_title']} (day {link['day']})")

    for row in database.get_life_history():
        if row["dice"] in (1, 20):
            choice = (
                row["day"],
                row["event_title"],
                (row["chosen_option"] or "").removesuffix(FATE_MARK),
            )
            scores[choice] += SCORE_PER_NATURAL_20_OR_1
            came_of_it[choice].insert(0, f"a natural {row['dice']}")

    top = sorted(scores, key=lambda choice: (-scores[choice], choice[0]))[:TURNING_POINTS_SHOWN]

    return [
        {
            "day": day,
            "event_title": title,
            "option_label": label,
            "came_of_it": _unique(came_of_it[day, title, label]),
        }
        for day, title, label in sorted(top)
    ]


def turning_points_text() -> str:
    """The turning points as lines for players (empty if there are none yet)."""

    lines = []

    for point in turning_points():
        shown = point["came_of_it"][:CONSEQUENCES_SHOWN]
        more = len(point["came_of_it"]) - len(shown)
        lines.append(
            f"Day {point['day']}, **{point['event_title']}**: {point['option_label']} "
            f"{EMOJI.LED_TO} {', '.join(shown)}" + (f" and {more} more" if more else "")
        )

    return "\n".join(lines)
