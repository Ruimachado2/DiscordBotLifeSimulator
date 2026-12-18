"""
Writes docs/emoji_list.md: every emoji the game shows, where it comes from and
what it's next to, so they can all be looked over in one place and
repeats spotted.

    python -m playtester.emoji_list

It reads the code rather than a list kept by hand, so nothing is left
out: the named emojis in engine/data/emojis.py, the "emoji" fields of
the data tables, and emojis written into text (titles, labels, card
text). Docstrings and comments are skipped. tests/test_emojis.py fails
when the file is out of date, so run this after changing an emoji.

Emojis you considered and didn't pick go in
engine/data/emoji_alternatives.py, keyed by the "Where" shown in the
list, so they're shown next to the chosen one.
"""

import ast
import re
from collections import defaultdict
from pathlib import Path
from typing import NamedTuple

from engine.data.emoji_alternatives import EMOJI_ALTERNATIVES
from engine.data.emojis import EMOJI_CHARACTERS, EMOJI_MARKS

ROOT = Path(__file__).resolve().parent.parent
LIST_FILE = ROOT / "docs" / "emoji_list.md"
SCANNED = ["engine", "events", "game"]
# Not shown in the game: its emojis appear as alternatives instead.
NOT_SCANNED = ROOT / "engine" / "data" / "emoji_alternatives.py"
# Names that hold the emoji ranges used to find emojis, not emojis shown in the game.
NOT_LISTED = {"EMOJI_CHARACTERS", "EMOJI_MARKS"}

# One emoji, with what can follow it: a skin tone, the "show as emoji"
# mark, or a joiner and another emoji (a black cat is cat + joiner + black).
_BASE = f"[{EMOJI_CHARACTERS}]"
EMOJI_PATTERN = re.compile(f"{_BASE}(?:[{EMOJI_MARKS}]|\u200d{_BASE})*")


class EmojiUse(NamedTuple):
    """One emoji in one place."""

    emoji: str
    file: str
    where: str  # the name or entry it belongs to, e.g. "MOODLETS › mood_cheerful"
    text: str  # the text it's shown in, when it isn't the emoji alone


def _docstrings(tree: ast.Module) -> set[int]:
    """The ids of the string nodes that are docstrings."""
    found = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Module | ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef):
            body = node.body
            if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant):
                found.add(id(body[0].value))
    return found


def _sibling(entry: ast.Dict, key: str) -> str:
    """The text under this key in the same table entry, or "" if there is none."""
    for entry_key, value in zip(entry.keys, entry.values, strict=True):
        is_key = isinstance(entry_key, ast.Constant) and entry_key.value == key
        if is_key and isinstance(value, ast.Constant) and isinstance(value.value, str):
            return value.value
    return ""


def _entry_text(node: ast.AST, parents: dict[int, ast.AST]) -> str:
    """For an "emoji" field, the name or text shown with it in the same entry."""
    entry = parents.get(id(node))
    if not isinstance(entry, ast.Dict):
        return ""
    for key in ("name", "title", "text", "label"):
        if _sibling(entry, key):
            return _sibling(entry, key)
    return ""


def _where(node: ast.AST, parents: dict[int, ast.AST]) -> str:
    """
    The names leading to a string, from the outside in: the variable or
    class it's assigned in, then each dict key on the way down.
    """
    names: list[str] = []
    child = node
    parent = parents.get(id(child))
    while parent is not None:
        if isinstance(parent, ast.Dict):
            for key, value in zip(parent.keys, parent.values, strict=True):
                if value is child and isinstance(key, ast.Constant) and key.value != "emoji":
                    names.append(str(key.value))
        elif isinstance(parent, ast.List | ast.Tuple) and isinstance(child, ast.Dict):
            entry_id = _sibling(child, "id")  # an entry in a list, like an omen: name it by its id
            if entry_id:
                names.append(entry_id)
        elif isinstance(parent, ast.Assign | ast.AnnAssign):
            targets = parent.targets if isinstance(parent, ast.Assign) else [parent.target]
            names += [target.id for target in targets if isinstance(target, ast.Name)]
        elif isinstance(parent, ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef):
            names.append(parent.name if isinstance(parent, ast.ClassDef) else f"{parent.name}()")
        child = parent
        parent = parents.get(id(child))
    return " › ".join(reversed(names)) or "(top level)"


def find_emojis() -> list[EmojiUse]:
    """Every emoji written in the scanned folders, in file order."""
    uses = []
    for folder in SCANNED:
        for file in sorted((ROOT / folder).rglob("*.py")):
            if file == NOT_SCANNED:
                continue
            tree = ast.parse(file.read_text(encoding="utf-8"))
            skipped = _docstrings(tree)
            parents = {
                id(child): node for node in ast.walk(tree) for child in ast.iter_child_nodes(node)
            }
            strings = [
                node
                for node in ast.walk(tree)
                if isinstance(node, ast.Constant)
                and isinstance(node.value, str)
                and id(node) not in skipped
            ]
            for node in sorted(strings, key=lambda n: (n.lineno, n.col_offset)):
                assert isinstance(node.value, str)
                text = node.value.strip()
                shown = _entry_text(node, parents) if EMOJI_PATTERN.fullmatch(text) else text
                shown = " ".join(shown.split())
                where = _where(node, parents)
                if where in NOT_LISTED:
                    continue
                for emoji in EMOJI_PATTERN.findall(text):
                    relative = file.relative_to(ROOT).as_posix()
                    uses.append(EmojiUse(emoji, relative, where, shown))
    return uses


def _same(emoji: str) -> str:
    """The emoji without the "show as emoji" mark, so ❄ and ❄️ count as one."""
    return emoji.replace("\ufe0f", "")


def _quoted(text: str, length: int = 40) -> str:
    """A short quote of the text, to tell apart uses with the same name."""
    if not text:
        return ""
    short = text if len(text) <= length else text[: length - 1] + "…"
    return f' "{_cell(short)}"'


def _cell(text: str) -> str:
    """Text that's safe inside a Markdown table cell."""
    return text.replace("|", "\\|")


def build_list() -> str:
    """The whole of docs/emoji_list.md."""
    uses = find_emojis()
    by_emoji: dict[str, list[EmojiUse]] = defaultdict(list)
    for use in uses:
        by_emoji[_same(use.emoji)].append(use)
    repeats = {emoji: places for emoji, places in by_emoji.items() if len(places) > 1}

    lines = [
        "# Every emoji in the game",
        "",
        "Written by `python -m playtester.emoji_list` from the code: don't edit it by hand.",
        "To change an emoji, edit it in the file named above its table, then run that command again.",
        "Emojis considered and not picked are kept in `engine/data/emoji_alternatives.py`.",
        "",
        f"{len(uses)} uses of {len(by_emoji)} different emojis, {len(repeats)} of them used in more than one place.",
        "",
        "## Used in more than one place",
        "",
        "| Emoji | Uses | Where |",
        "|---|---|---|",
    ]
    for places in sorted(repeats.values(), key=len, reverse=True):
        where = "<br>".join(f"{_cell(use.where)}{_quoted(use.text)} ({use.file})" for use in places)
        lines.append(f"| {places[0].emoji} | {len(places)} | {where} |")

    by_file: dict[str, list[EmojiUse]] = defaultdict(list)
    for use in uses:
        by_file[use.file].append(use)
    lines += ["", "## By file"]
    for file, file_uses in by_file.items():
        lines += [
            "",
            f"### {file}",
            "",
            "| Emoji | Where | Text | Alternatives | Repeats |",
            "|---|---|---|---|---|",
        ]
        for use in file_uses:
            alternatives = " ".join(EMOJI_ALTERNATIVES.get(use.where, []))
            repeat_count = len(by_emoji[_same(use.emoji)])
            repeated = f"×{repeat_count}" if repeat_count > 1 else ""
            lines.append(
                f"| {use.emoji} | {_cell(use.where)} | {_cell(use.text)} | {alternatives} | {repeated} |"
            )
    return "\n".join(lines) + "\n"


def unknown_alternatives() -> list[str]:
    """EMOJI_ALTERNATIVES keys that no longer match a place in the list."""
    places = {use.where for use in find_emojis()}
    return [where for where in EMOJI_ALTERNATIVES if where not in places]


def main() -> None:
    LIST_FILE.write_text(build_list(), encoding="utf-8", newline="\n")
    print(f"Wrote {LIST_FILE.name}")


if __name__ == "__main__":
    main()
