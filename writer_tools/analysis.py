"""
What the writers' tools share: reading story files into cards, finding
the flags and chains in a set of cards, and helping with mistakes ("did
you mean...").
"""

import difflib
import re
from collections import defaultdict
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import engine
import events
from engine.chains import triggers_of
from engine.data.cast import CAST
from engine.data.constants import (
    EFFECT_SIZES,
    HOUSING,
    MONEY_SIZES,
    PARTNER_STATUSES,
    STAGE_IDS,
    STATS,
    TEXT_FIELDS,
)
from engine.data.experiences import EXPERIENCES
from engine.data.factions import FACTIONS
from engine.data.forms import FORMS
from engine.data.moodlets import MOODLETS
from engine.data.past import OUTCOME_WORDS
from engine.data.personality import PERSONALITY
from engine.data.places import PLACES
from engine.data.traits import TRAITS
from engine.types import Event, Option
from events import story_files

ROOT = Path(__file__).resolve().parent.parent

# The outcome groups a story branches on: a win and a loss.
BRANCHES = ("win", "loss")


@dataclass
class Finding:
    """One thing a tool found: an error stops the story, a warning or note is advice."""

    level: str  # "error", "warning" or "note"
    where: str
    message: str


@dataclass
class FlagUse:
    """Which cards set, clear and need one flag."""

    sets: list[str] = field(default_factory=list)
    clears: list[str] = field(default_factory=list)
    needs: list[str] = field(default_factory=list)
    blocks: list[str] = field(default_factory=list)


@dataclass
class StoryFile:
    """A story file read in: its cards, and the mistakes found reading it."""

    path: Path
    name: str
    cards: list[Event]
    problems: list[str]


def read_file(path: Path) -> StoryFile:
    """Read one story file (a draft too) into cards ready for the engine's checks."""

    problems: list[str] = []
    root = path.resolve().parent.parent
    raw = story_files.read_story(path.resolve(), root, problems)
    cards: list[Event] = []

    for card, category, _ in raw:
        event: Event = events.typing_cast("Event", card)
        events._prepare(event, category)
        cards.append(event)

    return StoryFile(path, path.resolve().relative_to(root).as_posix(), cards, problems)


@contextmanager
def registered(cards: list[Event]) -> Iterator[None]:
    """Make these cards findable by id for a while, as if the game had loaded them."""

    before = {card["id"]: events._BY_ID.get(card["id"]) for card in cards}

    for card in cards:
        events._BY_ID[card["id"]] = card

    try:
        yield
    finally:
        for card_id, old in before.items():
            if old is None:
                events._BY_ID.pop(card_id, None)
            else:
                events._BY_ID[card_id] = old


def game_cards(replacing: list[Event] | None = None) -> list[Event]:
    """Every card in the game, with these cards in place of any with the same ids."""

    replacing = replacing or []
    ids = {card["id"] for card in replacing}
    return [card for card in events.EVENTS if card["id"] not in ids] + replacing


# ---------------------------------------------------------------- hints


def vocabulary(cards: list[Event], story_cards: list[Event]) -> list[str]:
    """Every word a card can get wrong: fields, stats, flags, ids, outcomes..."""

    words: set[str] = set(engine.cards.EVENT_FIELDS) | set(engine.cards.OPTION_FIELDS)
    words |= set(STATS) | set(OUTCOME_WORDS) | set(PLACES) | set(FORMS) | set(FACTIONS)
    words |= set(HOUSING) | set(PARTNER_STATUSES) | set(STAGE_IDS) | set(EXPERIENCES)
    words |= set(PERSONALITY) | set(EFFECT_SIZES) | set(MONEY_SIZES) | set(TRAITS)
    words |= set(MOODLETS) | set(flag_index(cards))

    words |= {card["id"] for card in cards}

    for card in story_cards:
        # A story's cards can be named by their short ids: "found" for "lost_dog_found".
        parts = card["id"].split("_")
        words |= {"_".join(parts[start:]) for start in range(len(parts))}
    return sorted(words)


def friendly(problem: str, words: list[str]) -> str:
    """A card checker's message, without file names of the code, and with a hint for typos."""

    problem = re.sub(r" \(see [^)]*\)", "", problem)
    typo = re.search(r"unknown [a-z ]+ '([^']+)'", problem)

    if typo and "Did you mean" not in problem:
        close = difflib.get_close_matches(typo.group(1), words, n=3, cutoff=0.7)

        if close:
            problem += f" Did you mean {' or '.join(repr(word) for word in close)}?"

    return problem


# ---------------------------------------------------------------- flags


def _flag_lists(sets: Any) -> list[str]:
    flags = sets.get("flags", []) if isinstance(sets, dict) else []
    return [flag for flag in flags if isinstance(flag, str)]


def _each_part(card: Event) -> Iterator[tuple[str, dict[str, Any]]]:
    """The card and each option, with a name for where it is ("option 'Sign up'")."""

    yield "the card", dict(card)

    for option in card["options"]:
        yield f"option '{option.get('label')}'", dict(option)


def flag_index(cards: list[Event]) -> dict[str, FlagUse]:
    """Every flag the cards set, clear, need or must not have: {flag: FlagUse}."""

    index: dict[str, FlagUse] = defaultdict(FlagUse)

    for card in cards:
        for _, part in _each_part(card):
            for sets in (
                "choice_sets",
                "sets",
                "failure_sets",
                "critical_success_sets",
                "mild_success_sets",
                "high_failure_sets",
                "critical_failure_sets",
            ):
                for flag in _flag_lists(part.get(sets)):
                    use = index[flag.lstrip("-")]
                    target = use.clears if flag.startswith("-") else use.sets
                    if card["id"] not in target:
                        target.append(card["id"])

            for flag in _flag_lists(part.get("conditions")):
                use = index[flag.lstrip("-")]
                target = use.blocks if flag.startswith("-") else use.needs
                if card["id"] not in target:
                    target.append(card["id"])

    return dict(index)


def engine_flag(flag: str) -> bool:
    """Flags the game itself sets, not any card: traits, moods and the like."""

    return (
        flag in TRAITS
        or flag in MOODLETS
        or flag.startswith(("mood_", "mut_", "inj_", "item_", "was_", "wanted_", "disaster_"))
        or flag in {"depressed", "gone_mad", "demon_haunting", "best_friend"}
    )


# --------------------------------------------------------------- chains


def _entries(rule: Any) -> list[dict[str, Any]]:
    entries = [rule] if isinstance(rule, dict) else rule if isinstance(rule, list) else []
    return [entry for entry in entries if isinstance(entry, dict)]


def bookings(card: Event) -> list[tuple[str, str, str]]:
    """The cards this card books for later: (card id, "option label", "when"), from its followups."""

    booked = []

    for label, part in _each_part(card):
        for field_name, when in (
            ("followup", "on a success"),
            ("failure_followup", "on a failure"),
        ):
            followup = part.get(field_name)
            if isinstance(followup, dict) and "event" in followup:
                booked.append((followup["event"], label, when))

    return booked


def leads_to(everything: list[Event]) -> set[str]:
    """The ids of every card some other card books (by "after" or a followup)."""

    booked = {card["id"] for card in everything if "after" in card}

    for card in everything:
        booked |= {card_id for card_id, _, _ in bookings(card)}

    return booked


def option_outcomes_followed(card: Event, option: Option, everything: list[Event]) -> set[str]:
    """Which of win and loss have a card following this option (by "after")."""

    followed: set[str] = set()

    for other in everything:
        for trigger in triggers_of(other):
            if trigger.get("event") != card["id"]:
                continue
            if "option" in trigger and trigger["option"] != option["key"]:
                continue

            words = trigger.get("outcome", "any")
            names = {
                name
                for word in ([words] if isinstance(words, str) else words)
                for name in OUTCOME_WORDS.get(word, [])
            }

            for branch in BRANCHES:
                if names & set(OUTCOME_WORDS[branch]):
                    followed.add(branch)

    return followed


def chain_findings(cards: list[Event], everything: list[Event]) -> list[Finding]:
    """Advice about a story's chains: cards nothing leads to, and branches that stop."""

    findings: list[Finding] = []
    booked = leads_to(everything)

    for card in cards:
        where = f"card '{card['id']}'"

        if card.get("followup_only") and card["id"] not in booked:
            findings.append(
                Finding(
                    "warning",
                    where,
                    "nothing leads to this card, so it can never happen. Give it an 'after', "
                    "or have another card book it.",
                )
            )

    if cards and all(card.get("followup_only") for card in cards):
        findings.append(
            Finding(
                "warning",
                "the story",
                "every card needs another card to bring it, so the story can never start. "
                "Make the first card one that has no 'after'.",
            )
        )

    for card in cards:
        for option in card["options"]:
            followed = option_outcomes_followed(card, option, everything)

            for branch in BRANCHES:
                if followed and branch not in followed:
                    findings.append(
                        Finding(
                            "note",
                            f"card '{card['id']}'",
                            f"after '{option['key']}' and a {branch}, no card follows: "
                            "the story ends there. That's fine if it's meant.",
                        )
                    )

    return findings


def _trigger_branches(trigger: dict[str, Any]) -> list[str]:
    """Which of win and loss a trigger's outcome covers."""

    words = trigger.get("outcome", "any")
    names = {
        n
        for word in ([words] if isinstance(words, str) else words)
        for n in OUTCOME_WORDS.get(word, [])
    }
    return [branch for branch in BRANCHES if names & set(OUTCOME_WORDS[branch])]


def path_findings(cards: list[Event], everything: list[Event]) -> list[Finding]:
    """
    A card that follows a win or a loss but needs a flag the picked option
    only gives on the other one: it could never happen.
    """

    findings = []
    by_id = {card["id"]: card for card in everything}

    for card in cards:
        needed = [f for f in _flag_lists(card.get("conditions")) if not f.startswith("-")]

        for trigger in triggers_of(card):
            source = by_id.get(trigger.get("event", ""))

            if source is None:
                continue

            for flag in needed:
                if any(
                    flag in _flag_lists(other.get("sets", {}))
                    or any(
                        flag in _flag_lists(o.get(key))
                        for o in other["options"]
                        for key in ("choice_sets", "sets", "failure_sets")
                    )
                    for other in everything
                    if other["id"] != source["id"]
                ):
                    continue

                for option in source["options"]:
                    if "option" in trigger and trigger["option"] != option["key"]:
                        continue

                    for branch in _trigger_branches(trigger):
                        key = "sets" if branch == "win" else "failure_sets"
                        given = (
                            _flag_lists(source.get("sets"))
                            + _flag_lists(option.get("choice_sets"))
                            + _flag_lists(option.get(key))
                        )

                        # A card that follows one outcome alone may get its
                        # flag from that outcome's own sets.
                        word = trigger.get("outcome")
                        if word == "mild_success":
                            given += _flag_lists(option.get("mild_success_sets"))
                        elif word == "failure":
                            given += _flag_lists(option.get("high_failure_sets"))
                        elif word == "critical_failure":
                            given += _flag_lists(option.get("critical_failure_sets"))

                        if flag not in given:
                            findings.append(
                                Finding(
                                    "warning",
                                    f"card '{card['id']}'",
                                    f"it follows a {branch} on '{option['key']}' in '{source['id']}' but needs "
                                    f"the flag '{flag}', which that option doesn't give on a {branch}. "
                                    f"Add the flag to its '{key}', or the card can never happen.",
                                )
                            )

    return findings


def flag_findings(cards: list[Event], everything: list[Event]) -> list[Finding]:
    """Advice about flags: needed but never given (often a typo), or given but never used."""

    mine = flag_index(cards)
    overall = flag_index(everything)
    findings: list[Finding] = []

    for flag, use in sorted(mine.items()):
        if use.needs and not overall[flag].sets and not engine_flag(flag):
            close = difflib.get_close_matches(
                flag, [f for f in overall if overall[f].sets], n=2, cutoff=0.7
            )
            hint = f" Did you mean {' or '.join(repr(f) for f in close)}?" if close else ""
            findings.append(
                Finding(
                    "warning",
                    f"flag '{flag}'",
                    f"needed by {', '.join(use.needs)} but no card gives it.{hint} "
                    "(Flags the game itself gives, like 'depressed', are fine.)",
                )
            )

    return findings


PLACEHOLDER_NEEDS = {
    "partner": "partner",
    "child": "children",
    "pet": "pets",
}


def text_findings(cards: list[Event]) -> list[Finding]:
    """Cards that name a person in the text without checking they exist."""

    findings = []

    for card in cards:
        text = " ".join(
            str(value)
            for _, part in _each_part(card)
            for name, value in part.items()
            if isinstance(value, str) and name in (*TEXT_FIELDS, "title", "description")
        )
        wanted = set(re.findall(r"\{(\w+)\}", text))
        checked = set(card.get("conditions", {}))

        for placeholder, condition in PLACEHOLDER_NEEDS.items():
            if placeholder in wanted and condition not in checked:
                findings.append(
                    Finding(
                        "warning",
                        f"card '{card['id']}'",
                        f"the text uses {{{placeholder}}} but the card doesn't check "
                        f"'{condition}' in 'when'. (Fine if an earlier card in the chain made sure.)",
                    )
                )

        for role in CAST:
            if role in wanted and "cast" not in checked:
                findings.append(
                    Finding(
                        "warning",
                        f"card '{card['id']}'",
                        f"the text uses {{{role}}} but the card has no 'cast' condition for them.",
                    )
                )

    return findings
