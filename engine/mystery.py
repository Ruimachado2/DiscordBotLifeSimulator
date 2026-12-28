"""
The town mystery (data/mystery.py): a case that has the police puzzled,
once in every life. Its cards are in events/mystery/.

Nothing about the case is saved but flags: which case it is and who did
it come from the life's fate seed, so they never change half-way. day.py
calls update_mystery() on every new day, which books the next card and
says what was found out. A card finds a clue with a "clue_" flag.

An option with "accuses" names a suspect. The truth decides whether it
works (truth_level(), used by rolls.py): the dice only decide how well.
"""

import random

import database
from events import get_event

from .cast import apply_cast_changes
from .data.cast import CAST, MET
from .data.constants import MILD_FAILURE, MILD_SUCCESS
from .data.emojis import EMOJI
from .data.mystery import (
    ANY_CLUE,
    CASES,
    CLUE_PREFIX,
    DAYS_BETWEEN_MYSTERY_CARDS,
    FACTS,
    MYSTERY_CARDS,
    MYSTERY_FIRST_DAY,
    MYSTERY_LAST_DAY,
    MYSTERY_OPEN,
    MYSTERY_SOLVED,
    MYSTERY_UNSOLVED,
    SUSPECTS,
    WRONG_ACCUSATION_OPINION,
)
from .effects import apply_flag_changes
from .places import is_home
from .stages import fits_form
from .types import Character, DayReport, MysteryCase

TRUTH_DECIDES = "The truth decides this one, not the dice"


def _draw(character: Character, what: str) -> random.Random:
    return random.Random(f"{character.get('fate_seed', 0)}:mystery:{what}")


def case_of(character: Character) -> MysteryCase:
    """This life's case."""

    return CASES[_draw(character, "case").choice(sorted(CASES))]


def culprit_of(character: Character) -> str:
    """Who did it, as their role in the cast. Never show this before the case is over."""

    return _draw(character, "culprit").choice(sorted(SUSPECTS))


def mystery_day(character: Character) -> int:
    """The day of the life the case opens."""

    return _draw(character, "day").randint(MYSTERY_FIRST_DAY, MYSTERY_LAST_DAY)


def case_values(character: Character) -> dict[str, str]:
    """What {case}, {case_story} and {case_scene} become in card text."""

    case = case_of(character)
    return {"case": case["name"], "case_story": case["story"], "case_scene": case["scene"]}


def truth_level(suspect: str, character: Character, level: int) -> int:
    """
    The outcome level of accusing somebody: always a success if they did
    it and always a failure if they didn't, however the dice fell.
    """

    if suspect == culprit_of(character):
        return max(level, MILD_SUCCESS)

    return min(level, MILD_FAILURE)


# -----------------------------------
# CLUES
# -----------------------------------


def clues_found(character: Character) -> list[str]:
    """The facts the channel has a clue about."""

    return [fact for fact in FACTS if f"{CLUE_PREFIX}{fact}" in character["flags"]]


def clue_text(fact: str, character: Character) -> str:
    """What the clue about this fact says. Clues are always true."""

    # Facts are named by a variable, so mypy sees a plain dict.
    culprit = dict(SUSPECTS[culprit_of(character)])
    return FACTS[fact][str(culprit[fact])][1]


def fits_clues(suspect: str, character: Character) -> bool:
    """Could this suspect have done it, going by the clues found and who's been cleared?"""

    facts = dict(SUSPECTS[suspect])
    culprit = dict(SUSPECTS[culprit_of(character)])

    return suspect not in cleared_suspects() and all(
        facts[fact] == culprit[fact] for fact in clues_found(character)
    )


def cleared_suspects() -> list[str]:
    """Suspects the channel has already accused without being right."""

    accused = [
        (option["accuses"], card, option["key"])
        for card in MYSTERY_CARDS
        if (event := get_event(card))
        for option in event["options"]
        if "accuses" in option
    ]
    return [suspect for suspect, card, key in accused if database.has_happened(card, key)]


# -----------------------------------
# DAY BY DAY
# -----------------------------------


def update_mystery(report: DayReport, character: Character) -> list[str]:
    """
    The case on a new day: turn "clue_any" into a real clue, upset anyone
    wrongly accused, and book the next card. Returns what was found out.
    """

    had_all = len(clues_found(character)) == len(FACTS) and ANY_CLUE in character["flags"]
    character = _use_any_clue(character)
    news = _news(report["character_before"], character)

    if had_all:
        news.append(
            f"{EMOJI.CASE_FILE} It only confirms the clues you already had: that's all of them"
        )

    _upset_the_accused(report)
    card = _next_card(character)

    if card and not any(event_id in MYSTERY_CARDS for event_id, _ in database.get_scheduled()):
        first = card == MYSTERY_CARDS[0]
        day = character["day"] + (0 if first else DAYS_BETWEEN_MYSTERY_CARDS)
        database.schedule_event(card, day)

        # Only today's mystery card led to it: any other day would claim the credit.
        if report["event"]["id"] in MYSTERY_CARDS:
            report["scheduled"].append((card, day))

    return news


def _use_any_clue(character: Character) -> Character:
    if ANY_CLUE not in character["flags"]:
        return character

    found = clues_found(character)
    left = [fact for fact in FACTS if fact not in found]
    changes = [f"-{ANY_CLUE}"] + ([f"{CLUE_PREFIX}{random.choice(left)}"] if left else [])
    database.set_character(flags=apply_flag_changes(character["flags"], changes))
    return database.get_character()


def _news(before: Character, now: Character) -> list[str]:
    """New clues, and the truth once the case is over."""

    known = clues_found(before)
    news = [
        f"{EMOJI.CASE_FILE} **A clue!** {clue_text(fact, now)}"
        for fact in clues_found(now)
        if fact not in known
    ]

    if any(
        flag in now["flags"] and flag not in before["flags"]
        for flag in (MYSTERY_SOLVED, MYSTERY_UNSOLVED)
    ):
        news.append(f"{EMOJI.CASE_FILE} {mystery_ending(now)}")

    return news


def _upset_the_accused(report: DayReport) -> None:
    """Somebody wrongly accused thinks less of a character they know."""

    option, result = report["option"], report["result"]

    if option is None or result is None or "accuses" not in option:
        return

    accused = option["accuses"]
    person = database.get_cast().get(accused)
    met = person is not None and person["met"] == MET

    if result["level"] <= MILD_FAILURE and met:
        report["cast_changes"] += apply_cast_changes({accused: WRONG_ACCUSATION_OPINION})


def _next_card(character: Character) -> str | None:
    """The next part of the case, or None if it's over, not due or has to wait."""

    flags = character["flags"]

    if MYSTERY_SOLVED in flags or MYSTERY_UNSOLVED in flags or not is_home(character):
        return None

    if MYSTERY_OPEN not in flags and character["day"] < mystery_day(character):
        return None

    card = next((card for card in MYSTERY_CARDS if not database.has_happened(card)), None)
    event = get_event(card) if card else None

    # A frog can't help the police: the case waits.
    return card if event and fits_form(event, character) else None


# -----------------------------------
# WHAT PLAYERS SEE
# -----------------------------------


def mystery_text(character: Character) -> str | None:
    """The case file: the clues so far and the suspects (None with no open case)."""

    if MYSTERY_OPEN not in character["flags"]:
        return None

    case = case_of(character)
    found = clues_found(character)
    cleared = cleared_suspects()
    lines = [f"**{case['name']}**: {case['story']}.", "", "**Clues**"]
    lines += [f"• {clue_text(fact, character)}" for fact in found]

    if len(found) < len(FACTS):
        lines.append(f"• ({len(FACTS) - len(found)} still to find)")

    lines += ["", "**Suspects**"]

    for role, suspect in SUSPECTS.items():
        facts = ", ".join(FACTS[fact][str(value)][0] for fact, value in suspect.items())
        ruled_out = " (accused, and cleared)" if role in cleared else ""
        lines.append(f"{CAST[role]['emoji']} {CAST[role]['name']}: {facts}{ruled_out}")

    return "\n".join(lines)


def mystery_ending(character: Character) -> str | None:
    """How the case turned out, for its last day and the end of the life (None if it never opened)."""

    flags = character["flags"]
    case, culprit = case_of(character), culprit_of(character)
    truth = f"It was **{CAST[culprit]['name']}**. {case['confessions'][culprit]}"

    if MYSTERY_SOLVED in flags:
        return f"**{case['name']}** is solved! {truth}"

    if MYSTERY_UNSOLVED in flags or MYSTERY_OPEN in flags:
        return f"**{case['name']}** was never solved, but the truth came out in the end. {truth}"

    return None
