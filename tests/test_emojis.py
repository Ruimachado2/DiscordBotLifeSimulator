"""
Every emoji the code prints lives in engine/data/emojis.py, so changing
one means changing one line. These tests fail when an emoji is typed
straight into the code instead.

Data tables (engine/data/) and event cards (events/) keep their own
emojis: each belongs to one entry there. Comments and docstrings may show
emojis as examples.
"""

import ast
import re
from pathlib import Path

from engine import EMOJI
from engine.data.emojis import EMOJI_CHARACTERS

ROOT = Path(__file__).resolve().parent.parent
CHECKED = ["engine", "game", "playtester", "main.py", "playtest.py"]
SKIPPED = ROOT / "engine" / "data"

EMOJI_PATTERN = re.compile(f"[{EMOJI_CHARACTERS}]")
# Ordinary punctuation in that range that isn't an emoji.
ALLOWED = {"×", "–", "→"}


def python_files():
    for name in CHECKED:
        path = ROOT / name
        for file in [path] if path.is_file() else sorted(path.rglob("*.py")):
            if SKIPPED not in file.parents:
                yield file


def docstrings(tree):
    """The string nodes that are docstrings, which may show emojis."""
    for node in ast.walk(tree):
        if isinstance(node, ast.Module | ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef):
            body = node.body
            if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant):
                yield body[0].value


def raw_emojis(file):
    tree = ast.parse(file.read_text(encoding="utf-8"))
    skip = {id(node) for node in docstrings(tree)}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in skip:
            for found in EMOJI_PATTERN.findall(node.value):
                if found not in ALLOWED:
                    yield node.lineno, found


def test_no_emoji_typed_into_the_code():
    found = [
        f"{file.relative_to(ROOT)}:{line}: {emoji}"
        for file in python_files()
        for line, emoji in raw_emojis(file)
    ]
    assert not found, "Use EMOJI.<NAME> (engine/data/emojis.py) instead of:\n" + "\n".join(found)


def test_every_emoji_constant_is_used():
    """A name nobody uses any more should be removed from the list."""
    code = "\n".join(file.read_text(encoding="utf-8") for file in python_files())
    names = [name for name in vars(EMOJI) if name.isupper()]
    unused = [name for name in names if not re.search(rf"\bEMOJI\.{name}\b", code)]
    assert not unused, f"Unused in engine/data/emojis.py: {unused}"


def test_emoji_list_is_current():
    """docs/emoji_list.md shows every emoji in the game, so it must match the code."""
    from playtester.emoji_list import LIST_FILE, build_list

    written = LIST_FILE.read_text(encoding="utf-8").replace("\r\n", "\n")
    assert written == build_list(), (
        "docs/emoji_list.md is out of date: run python -m playtester.emoji_list"
    )


def test_emoji_alternatives_name_real_places():
    """Each set of alternatives must point at an emoji that's still there."""
    from playtester.emoji_list import unknown_alternatives

    assert not unknown_alternatives(), (
        f"No emoji at these places any more: {unknown_alternatives()}"
    )
