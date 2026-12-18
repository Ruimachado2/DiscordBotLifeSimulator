"""
Check story files and say what's wrong in plain words.

    python -m writer_tools.check_story                 every file in stories/ (drafts too)
    python -m writer_tools.check_story stories/the_lost_dog.yaml

Errors must be fixed: the game won't load a story with one. Warnings are
advice (a card nothing leads to, a flag nobody sets...). Notes just point
out where a branch of the story ends. The exit code is 1 if any file has
an error.
"""

import argparse
import sys
from pathlib import Path

from engine.cards import card_problems
from engine.types import Event
from events import SOURCES, story_files

from .analysis import (
    ROOT,
    Finding,
    StoryFile,
    chain_findings,
    flag_findings,
    friendly,
    game_cards,
    path_findings,
    read_file,
    registered,
    text_findings,
    vocabulary,
)

SYMBOLS = {"error": "ERROR  ", "warning": "warning", "note": "note   "}


def check_file(story: StoryFile) -> list[Finding]:
    """Everything the tools can say about one story file."""

    findings = [Finding("error", "", problem) for problem in story.problems]
    others = [card for card in game_cards() if SOURCES.get(card["id"]) != story.name]
    taken = {card["id"] for card in others}

    for card in story.cards:
        if card["id"] in taken:
            findings.append(
                Finding(
                    "error", f"card '{card['id']}'", "another story or card already has this id"
                )
            )

    with registered(story.cards):
        words = vocabulary(game_cards(story.cards), story.cards)

        for card in story.cards:
            findings += [
                Finding("error", f"card '{card['id']}'", friendly(problem, words))
                for problem in card_problems(card)
            ]

    everything = others + story.cards
    findings += chain_findings(story.cards, everything)
    findings += path_findings(story.cards, everything)
    findings += flag_findings(story.cards, everything)
    findings += text_findings(story.cards)
    return findings


def report(story: StoryFile, findings: list[Finding]) -> int:
    """Print one file's findings; returns how many are errors."""

    errors = sum(finding.level == "error" for finding in findings)
    warnings = sum(finding.level == "warning" for finding in findings)
    status = "has errors" if errors else "is fine" if not warnings else "is fine, with advice"
    draft = " (a draft: the game ignores it)" if story.path.name.startswith("_") else ""
    print(f"\n{story.name}{draft}: {len(story.cards)} cards, {status}")

    for level in ("error", "warning", "note"):
        for finding in findings:
            if finding.level == level:
                where = f"{finding.where}: " if finding.where else ""
                print(f"  {SYMBOLS[level]}  {where}{finding.message}")

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check story files in plain words.")
    parser.add_argument(
        "files", nargs="*", type=Path, help="story files (default: all in stories/)"
    )
    args = parser.parse_args(argv)

    paths = args.files or story_files.story_files(story_files.STORIES_DIR, drafts=True)

    if not paths:
        print(f"No story files found in {story_files.STORIES_DIR.relative_to(ROOT)}.")
        return 0

    errors = 0

    for path in paths:
        story = read_file(path)
        errors += report(story, check_file(story))

    print("\n" + ("Fix the errors above." if errors else "All good."))
    return 1 if errors else 0


def check_cards(cards: list[Event]) -> list[str]:
    """The engine's problems with these cards (used by the tests)."""

    with registered(cards):
        return [problem for card in cards for problem in card_problems(card)]


if __name__ == "__main__":
    sys.exit(main())
