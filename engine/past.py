"""
Conditions that look back at what happened earlier in this life, so a
card can follow on from a past event without anyone setting a flag.

    {"happened": [{"event": "heist_the_crew", "option": "recruit_dennis", "outcome": "win"}]}
    {"not_happened": [{"event": "heist_the_offer"}]}

Each entry names an "event" (a card id) and may add:
    "option"       the option's key (its "key" on the card, or its label
                   in lower case with underscores: "Sign up" is "sign_up")
    "outcome"      a word from engine/data/past.py (win, big_win, loss,
                   big_loss, any), one of the six texts (success...), or
                   a list of them
    "within_days"  only in the last this many days
"happened" needs every entry to be true; "not_happened" needs every
entry to be false. The history is wiped when a new life starts.
"""

from typing import Any

import database

from .data.past import OUTCOME_WORDS
from .types import Character

ENTRY_FIELDS = {"event", "option", "outcome", "within_days"}


def _entries(rule: Any) -> list[dict[str, Any]]:
    """The entries of a rule: it may be one entry or a list of them."""

    return [rule] if isinstance(rule, dict) else list(rule)


def _outcome_names(outcome: str | list[str]) -> list[str]:
    """The saved outcome names an outcome word (or list of words) stands for."""

    words = [outcome] if isinstance(outcome, str) else outcome
    return [name for word in words for name in OUTCOME_WORDS[word]]


def _entry_happened(entry: dict[str, Any], character: Character) -> bool:
    since_day = None

    if "within_days" in entry:
        since_day = character["day"] - entry["within_days"]

    return database.has_happened(
        entry["event"],
        option_key=entry.get("option"),
        outcomes=_outcome_names(entry["outcome"]) if "outcome" in entry else None,
        since_day=since_day,
    )


def happened_in_last_days(entry: dict[str, Any], character: Character, days: int) -> bool:
    """Whether an entry happened in the last this many days (an entry's own "within_days" is ignored)."""

    return _entry_happened({**entry, "within_days": days}, character)


def describe_entry(entry: dict[str, Any]) -> str:
    """An entry in plain words, for messages: "heist_the_crew > recruit_dennis (win)"."""

    text = entry["event"]

    if "option" in entry:
        text += f" > {entry['option']}"
    if "outcome" in entry:
        text += f" ({entry['outcome'] if isinstance(entry['outcome'], str) else '/'.join(entry['outcome'])})"
    if "within_days" in entry:
        text += f" in the last {entry['within_days']} days"

    return text


def past_problems(happened: Any, not_happened: Any, character: Character) -> list[str]:
    """Why a card's "happened" / "not_happened" conditions aren't met (empty if they are)."""

    reasons = []

    for entry in _entries(happened or []):
        if not _entry_happened(entry, character):
            reasons.append(f"needs to have happened: {describe_entry(entry)}")

    for entry in _entries(not_happened or []):
        if _entry_happened(entry, character):
            reasons.append(f"must not have happened: {describe_entry(entry)}")

    return reasons


def past_rule_problems(where: str, rule: Any) -> list[str]:
    """Mistakes in a card's "happened" / "not_happened" rule: unknown cards, options or words."""

    # Imported here: the card checker loads while the engine is loading.
    from events import get_event

    if not isinstance(rule, (dict, list)) or not all(
        isinstance(entry, dict) for entry in _entries(rule)
    ):
        return [f'{where}: must be a list like [{{"event": "some_card_id"}}]']

    problems = []

    for entry in _entries(rule):
        for field in entry.keys() - ENTRY_FIELDS:
            problems.append(
                f"{where}: unknown field '{field}' (use {', '.join(sorted(ENTRY_FIELDS))})"
            )

        card = get_event(entry.get("event", ""))

        if card is None:
            problems.append(f"{where}: unknown event '{entry.get('event')}'")
        elif "option" in entry and entry["option"] not in [o["key"] for o in card["options"]]:
            problems.append(
                f"{where}: '{entry['option']}' is not an option of {card['id']} "
                f"(use {', '.join(o['key'] for o in card['options'])})"
            )

        words = (
            [entry["outcome"]]
            if isinstance(entry.get("outcome"), str)
            else entry.get("outcome", [])
        )

        if not isinstance(words, list):
            words = []
            problems.append(f"{where}: outcome must be a word or a list of words")

        for word in words:
            if word not in OUTCOME_WORDS:
                problems.append(
                    f"{where}: unknown outcome '{word}' (use {', '.join(OUTCOME_WORDS)})"
                )

        if "within_days" in entry and not isinstance(entry["within_days"], int):
            problems.append(f"{where}: within_days must be a number")

    return problems
