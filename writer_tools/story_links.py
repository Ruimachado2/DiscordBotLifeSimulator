"""
Write the "Story links" comment at the top of each Python card, so a reader
can see what it follows on from and what it leads to without searching.

    python -m writer_tools.story_links

It's generated from the loaded cards: never edit a block by hand. Run this
again after adding or changing a "followup", "failure_followup" or "after".
A test (tests/test_story_links.py) fails when a block is out of date.

Only booked links are listed: links through flags, "happened" conditions,
reaction cards and earned omens aren't.

  * "Always books": whichever of the card's own options is picked, and
    however the roll goes.
  * "May book": only for the options or outcomes listed.
  * "Follows": the cards that book this one.

"Option" means one of the card's own: an option the game adds to a poll (a
mutation's, the demon's) doesn't book the card's "followup"s.

Booked isn't the same as certain: a card with its own conditions is marked,
because they still have to hold on the day.
"""

import sys
from pathlib import Path

import events
from engine.chains import triggers_of
from engine.data.constants import CRITICAL_FAILURE, CRITICAL_SUCCESS, MILD_SUCCESS
from engine.data.past import OUTCOME_GROUPS, OUTCOME_WORDS
from engine.types import Event, Followup

from .analysis import ROOT

START = "# --- Story links (written by writer_tools.story_links: don't edit) ---"
END = "# --- End of story links ---"

LEVELS = list(range(CRITICAL_FAILURE, CRITICAL_SUCCESS + 1))
ALL_LEVELS = frozenset(LEVELS)

# A way of booking a card: the outcome levels that do it, and how long it waits.
Way = tuple[frozenset[int], str]
# {(from card id, to card id): {way: option keys}}
Links = dict[tuple[str, str], dict[Way, set[str]]]


def _wait(in_days: int | list[int]) -> str:
    if isinstance(in_days, list):
        return f"in {in_days[0]} to {in_days[1]} days"

    if in_days == 0:
        return "the same day"

    return "next day" if in_days == 1 else f"in {in_days} days"


def _levels(words: str | list[str]) -> frozenset[int]:
    """The outcome levels an "after" means by its outcome word(s)."""

    names = [words] if isinstance(words, str) else words
    wanted = {name for word in names for name in OUTCOME_WORDS[word]}

    return frozenset(level for level in LEVELS if OUTCOME_WORDS["any"][level] in wanted)


def find_links(cards: list[Event]) -> Links:
    """Every booking from one card to another, however it's written."""

    links: Links = {}
    by_id = {card["id"]: card for card in cards}

    def add(source: str, target: str, option: str, levels: frozenset[int], wait: str) -> None:
        links.setdefault((source, target), {}).setdefault((levels, wait), set()).add(option)

    def add_followup(
        source: str, followup: Followup | None, option: str, levels: frozenset[int]
    ) -> None:
        if followup:
            add(source, followup["event"], option, levels, _wait(followup["in_days"]))

    success = frozenset(level for level in LEVELS if level >= MILD_SUCCESS)

    for card in cards:
        for option in card["options"]:
            key = option["key"]
            add_followup(card["id"], card.get("followup"), key, ALL_LEVELS)
            add_followup(card["id"], option.get("followup"), key, success)
            add_followup(card["id"], option.get("failure_followup"), key, ALL_LEVELS - success)

        for trigger in triggers_of(card):
            source = by_id[trigger["event"]]
            levels = _levels(trigger.get("outcome", "any"))
            keys = [option["key"] for option in source["options"]]

            for key in [trigger["option"]] if "option" in trigger else keys:
                add(source["id"], card["id"], key, levels, _wait(trigger.get("in_days", 1)))

    return links


def _outcome_words(levels: frozenset[int]) -> str:
    """ "on a win", "on a big_loss"... or nothing for every outcome."""

    if levels == ALL_LEVELS:
        return ""

    for group, members in OUTCOME_GROUPS.items():
        if levels == frozenset(members):
            return f"on a {group.replace('_', ' ')}"

    return "on " + " or ".join(OUTCOME_WORDS["any"][level].lower() for level in sorted(levels))


def _when(card: Event, ways: dict[Way, set[str]]) -> str:
    """Which options and outcomes of a card make one booking, in a few words."""

    keys = [option["key"] for option in card["options"]]
    parts = []

    # An option that books it on a win and on a loss just books it.
    per_option: dict[tuple[str, str], frozenset[int]] = {}

    for (levels, wait), options in ways.items():
        for option in options:
            per_option[option, wait] = per_option.get((option, wait), frozenset()) | levels

    merged: dict[Way, set[str]] = {}

    for (option, wait), levels in per_option.items():
        merged.setdefault((levels, wait), set()).add(option)

    for (levels, wait), options in merged.items():
        if options >= set(keys):
            chosen = "any option"
        else:
            chosen = ", ".join(key for key in keys if key in options)
            others = [key for key in keys if key not in options]

            if len(others) < len(options):
                chosen = f"any option except {', '.join(others)}"

        parts.append(" ".join(filter(None, [chosen, _outcome_words(levels), f"({wait})"])))

    return "; ".join(sorted(parts))


def _is_certain(card: Event, ways: dict[Way, set[str]]) -> bool:
    """Is the card booked whatever option is picked and however the roll goes?"""

    covered: dict[str, set[int]] = {}

    for (levels, _), options in ways.items():
        for option in options:
            covered.setdefault(option, set()).update(levels)

    return all(covered.get(option["key"], set()) >= ALL_LEVELS for option in card["options"])


def card_files() -> dict[str, Path]:
    """The Python file of every card that has one (story cards don't)."""

    files = {}

    for name, module in sys.modules.items():
        event = getattr(module, "EVENT", None)

        if name.startswith("events.") and event and module.__file__:
            files[event["id"]] = Path(module.__file__)

    return files


def build_blocks() -> dict[Path, str]:
    """The block each Python card file should have ("" for a card with no links)."""

    cards = events.EVENTS
    by_id = {card["id"]: card for card in cards}
    files = card_files()
    links = find_links(cards)

    def name(card_id: str) -> str:
        if card_id in files:
            where = files[card_id].relative_to(ROOT / "events").as_posix()
        else:
            where = Path(events.SOURCES[card_id]).name

        return f"{card_id} [{where}]"

    blocks = {}

    for card_id, file in files.items():
        follows, always, maybe = [], [], []

        for (source, target), ways in links.items():
            when = _when(by_id[source], ways)

            if target == card_id:
                follows.append(f"#   {name(source)}: {when}")

            if source == card_id:
                note = ", if its conditions hold" if by_id[target].get("conditions") else ""

                if _is_certain(by_id[source], ways):
                    always.append(f"#   {name(target)}: {when}{note}")
                else:
                    maybe.append(f"#   {name(target)}: {when}{note}")

        lines = []

        for heading, entries in (
            ("Follows", follows),
            ("Always books", always),
            ("May book", maybe),
        ):
            if entries:
                lines += [f"# {heading}:", *sorted(entries)]

        blocks[file] = "\n".join([START, *lines, END]) if lines else ""

    return blocks


def with_block(text: str, block: str) -> str:
    """A card file's text with its block replaced (at the top, or removed)."""

    if text.startswith(START):
        text = text.split(END, 1)[1].lstrip("\n")

    return f"{block}\n\n{text}" if block else text


def out_of_date() -> list[Path]:
    """The card files whose block doesn't match the cards."""

    stale = []

    for file, block in build_blocks().items():
        text = file.read_text(encoding="utf-8")  # reads either kind of line ending as "\n"

        if with_block(text, block) != text:
            stale.append(file)

    return sorted(stale)


def main() -> None:
    blocks = build_blocks()
    stale = out_of_date()

    for file in stale:
        newline = "\r\n" if b"\r\n" in file.read_bytes() else "\n"
        text = with_block(file.read_text(encoding="utf-8"), blocks[file])
        file.write_text(text, encoding="utf-8", newline=newline)

    print(f"Updated {len(stale)} card files")


if __name__ == "__main__":
    main()
