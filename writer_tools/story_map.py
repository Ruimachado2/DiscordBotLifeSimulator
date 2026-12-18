"""
Draw a story: which card leads to which, and where each branch goes.

    python -m writer_tools.story_map                      every story in stories/
    python -m writer_tools.story_map stories/the_lost_dog.yaml
    python -m writer_tools.story_map the_lost_dog.yaml --out map.md

The output is Markdown: a diagram (Mermaid, which GitHub shows as a
picture), a table of what follows each option on a win and on a loss, and
the flags the story uses. Paste it into a GitHub comment or a .md file to
see the picture. Solid arrows are "this card brings that one"; dashed
arrows are "this card needs that to have happened".
"""

import argparse
import sys
from pathlib import Path
from typing import Any

from engine.chains import triggers_of
from engine.data.past import OUTCOME_WORDS
from engine.types import Event
from events import story_files

from .analysis import (
    BRANCHES,
    StoryFile,
    bookings,
    chain_findings,
    flag_index,
    game_cards,
    path_findings,
    read_file,
    registered,
)

Edge = tuple[str, str, str, bool]  # from, to, label, dashed


def _words(value: Any) -> str:
    return value if isinstance(value, str) else "/".join(value)


def _wait(trigger: dict[str, Any]) -> str:
    wait = trigger.get("in_days", 1)
    days = f"{wait[0]}-{wait[1]}" if isinstance(wait, list) else str(wait)
    return f"{days} day{'' if days == '1' else 's'} later"


def edges_of(cards: list[Event]) -> list[Edge]:
    """Every arrow of a story: what brings each card, and what it needs to have happened."""

    edges: list[Edge] = []

    def add(edge: Edge) -> None:
        if edge not in edges:
            edges.append(edge)

    for card in cards:
        for trigger in triggers_of(card):
            parts = [trigger.get("option", "any option"), _words(trigger.get("outcome", "any"))]
            add((trigger["event"], card["id"], f"{' · '.join(parts)}, {_wait(trigger)}", False))

        for target, source, when in bookings(card):
            add((card["id"], target, f"{source.replace('the card', 'always')}, {when}", False))

        for part in [card.get("conditions", {})] + [
            option.get("conditions", {}) for option in card["options"]
        ]:
            for rule in ("happened", "not_happened"):
                entries = part.get(rule, [])
                for entry in [entries] if isinstance(entries, dict) else entries:
                    parts = [entry.get("option", ""), _words(entry.get("outcome", ""))]
                    kind = "needs" if rule == "happened" else "must not have happened"
                    detail = " · ".join(p for p in parts if p)
                    add(
                        (
                            entry["event"],
                            card["id"],
                            f"{kind}{': ' + detail if detail else ''}",
                            True,
                        )
                    )

    return edges


def mermaid(cards: list[Event], everything: list[Event]) -> str:
    """The story as a Mermaid flowchart."""

    mine = {card["id"] for card in cards}
    titles = {card["id"]: card["title"] for card in everything}
    edges = edges_of(cards)
    outside = {end for a, b, _, _ in edges for end in (a, b)} - mine
    lines = ["flowchart TD"]

    for card in cards:
        title = card["title"].replace('"', "'")
        shape = ("([", "])") if not card.get("followup_only") else ("[", "]")
        lines.append(f'    {card["id"]}{shape[0]}"{title}"{shape[1]}')

    for card_id in sorted(outside):
        title = titles.get(card_id, card_id).replace('"', "'")
        lines.append(f'    {card_id}["{title} (another story)"]:::outside')

    for source, target, label, dashed in edges:
        arrow = "-.->" if dashed else "-->"
        lines.append(f'    {source} {arrow}|"{label.replace(chr(34), chr(39))}"| {target}')

    lines.append("    classDef outside stroke-dasharray: 4 4")
    return "\n".join(lines)


def branch_table(cards: list[Event], everything: list[Event]) -> list[str]:
    """For each option: which cards follow it on a win and on a loss."""

    rows = ["| Card | Option | After a win | After a loss |", "|---|---|---|---|"]

    for card in cards:
        for option in card["options"]:
            cells = []

            for branch in BRANCHES:
                names = set(OUTCOME_WORDS[branch])
                leads = []

                for other in everything:
                    for trigger in triggers_of(other):
                        words = trigger.get("outcome", "any")
                        covered = {
                            n
                            for w in ([words] if isinstance(words, str) else words)
                            for n in OUTCOME_WORDS.get(w, [])
                        }
                        if (
                            trigger.get("event") == card["id"]
                            and trigger.get("option", option["key"]) == option["key"]
                            and covered & names
                        ):
                            leads.append(other["id"])

                for target, source, when in bookings(card):
                    if source == f"option '{option.get('label')}'" and (
                        (branch == "win") == (when == "on a success")
                    ):
                        leads.append(target)

                cells.append(", ".join(f"`{lead}`" for lead in leads) if leads else "(story ends)")

            rows.append(
                f"| `{card['id']}` | {option['label']} (`{option['key']}`) | {cells[0]} | {cells[1]} |"
            )

    return rows


def render(story: StoryFile) -> str:
    """The whole Markdown page for one story file."""

    others = [card for card in game_cards() if card["id"] not in {c["id"] for c in story.cards}]
    everything = others + story.cards

    with registered(story.cards):
        findings = chain_findings(story.cards, everything) + path_findings(story.cards, everything)

    page = [
        f"# {story.name}",
        "",
        "```mermaid",
        mermaid(story.cards, everything),
        "```",
        "",
        "Round boxes can start the story on their own; square boxes only come when another card brings them.",
        "",
        "## What follows each option",
        "",
        *branch_table(story.cards, everything),
    ]

    flags = flag_index(story.cards)

    if flags:
        page += ["", "## Flags", ""]
        for flag, use in sorted(flags.items()):
            parts = [
                f"{label} {', '.join(cards)}"
                for label, cards in (
                    ("given by", use.sets),
                    ("taken away by", use.clears),
                    ("needed by", use.needs),
                    ("refused by", use.blocks),
                )
                if cards
            ]
            page.append(f"- `{flag}`: {'; '.join(parts)}")

    advice = [
        f"- {finding.where}: {finding.message}" for finding in findings if finding.level != "note"
    ]

    if advice:
        page += ["", "## Check these", "", *advice]

    return "\n".join(page) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Draw a story as a diagram and a table.")
    parser.add_argument(
        "files", nargs="*", type=Path, help="story files (default: all in stories/)"
    )
    parser.add_argument(
        "--out", type=Path, help="write the page to this file instead of printing it"
    )
    args = parser.parse_args(argv)
    paths = args.files or story_files.story_files(story_files.STORIES_DIR, drafts=True)

    if not paths:
        print("No story files found.")
        return 0

    page = "\n".join(render(read_file(path)) for path in paths)

    if args.out:
        args.out.write_text(page, encoding="utf-8")
        print(f"Wrote {args.out}")
    else:
        sys.stdout.buffer.write(page.encode("utf-8"))

    return 0


if __name__ == "__main__":
    sys.exit(main())
