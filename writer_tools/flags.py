"""
Search the flags: the notes cards leave for each other.

    python -m writer_tools.flags            every flag, with how many cards set and need it
    python -m writer_tools.flags umbrella   the flags with "umbrella" in the name, and which
                                            cards give, take away, need or refuse each one

Look here before inventing a flag: one may already say what you want.
"""

import argparse
import sys

from .analysis import FlagUse, engine_flag, flag_index, game_cards
from .flags_doc import concept_of


def line(label: str, cards: list[str]) -> str | None:
    return f"    {label}: {', '.join(cards)}" if cards else None


def describe(flag: str, use: FlagUse) -> list[str]:
    """A flag and the cards that use it, one line each."""

    note = " (also given by the game itself)" if engine_flag(flag) else ""
    rows = [
        f"  {flag}{note}",
        f"    listed in: docs/flags/{concept_of(flag, use)[0]}.md",
        line("given by", use.sets),
        line("taken away by", use.clears),
        line("needed by", use.needs),
        line("refused by", use.blocks),
    ]
    return [row for row in rows if row]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Search the flags cards use.")
    parser.add_argument("word", nargs="?", default="", help="part of a flag's name")
    args = parser.parse_args(argv)
    index = flag_index(game_cards())
    found = {flag: use for flag, use in sorted(index.items()) if args.word.lower() in flag.lower()}

    if not found:
        print(f"No flag has '{args.word}' in its name.")
        return 1

    if args.word:
        for flag, use in found.items():
            print("\n".join(describe(flag, use)))
    else:
        print(f"{len(found)} flags. Name, then how many cards give it / need it.\n")
        for flag, use in found.items():
            print(
                f"  {flag:<40} {len(use.sets):>3} give   {len(use.needs) + len(use.blocks):>3} need"
            )

    return 0


if __name__ == "__main__":
    sys.exit(main())
