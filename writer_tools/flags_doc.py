"""
Write docs/flags.md: every flag in the project, what it is where the game
says, and which cards give, take away, need or refuse it.

    python -m writer_tools.flags_doc

It's generated: never edit docs/flags.md by hand. Run this again after
adding cards or stories that use a new flag. (python -m writer_tools.flags
searches the same information from the terminal.)
"""

import sys
from pathlib import Path

from engine.data.moodlets import MOODLETS
from engine.data.mutations import MUTATIONS
from engine.data.traits import TRAITS

from .analysis import ROOT, FlagUse, flag_index, game_cards

FLAGS_DOC = ROOT / "docs" / "flags.md"

HEADER = """\
# Every flag in the game

A flag is a note the game keeps for the life: `has_green_umbrella`, `pet_toaster`.
Cards give flags (in `sets` or `failure_sets`), take them away (a minus in front),
and need or refuse them (in `conditions` / `when`).

**This file is generated.** Don't edit it. After adding cards or stories that use
a new flag, run `python -m writer_tools.flags_doc` to bring it up to date.
To search from the terminal instead: `python -m writer_tools.flags toaster`.

Look here before inventing a flag: one may already say what you want.

- **What it is** comes from the game's own lists (traits, moods, mutations, injuries).
  A flag with nothing there is just a note cards leave for each other.
- **Given by** lists the cards that give the flag. "the game" means no card does:
  the game itself gives it.
"""


def meanings() -> dict[str, str]:
    """What the game says each flag is, for the ones it knows: "Name: description"."""

    known: dict[str, str] = {}

    for table in (TRAITS, MOODLETS, MUTATIONS):
        for flag, info in table.items():
            known[flag] = f"{info['name']}: {info['description']}"

    return known


def cell(cards: list[str]) -> str:
    return ", ".join(f"`{card}`" for card in cards)


def row(flag: str, use: FlagUse, meaning: str) -> str:
    given = cell(use.sets) if use.sets else "the game"
    return (
        f"| `{flag}` | {meaning.replace('|', '/')} | {given} | {cell(use.clears)} | "
        f"{cell(use.needs)} | {cell(use.blocks)} |"
    )


def render() -> str:
    """The whole page."""

    index = flag_index(game_cards())
    known = meanings()

    # Flags only the game uses (a trait nobody's card gives) are listed too.
    flags = sorted(set(index) | set(known))
    rows = [row(flag, index.get(flag, FlagUse()), known.get(flag, "")) for flag in flags]

    return "\n".join(
        [
            HEADER,
            f"{len(flags)} flags.",
            "",
            "| Flag | What it is | Given by | Taken away by | Needed by | Refused by |",
            "|---|---|---|---|---|---|",
            *rows,
            "",
        ]
    )


def main() -> int:
    FLAGS_DOC.write_text(render(), encoding="utf-8", newline="\n")
    print(f"Wrote {Path(FLAGS_DOC).relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
