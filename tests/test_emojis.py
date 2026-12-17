"""
Every emoji the code prints lives in engine/data/emojis.py, so changing
one means changing one line. These tests fail when an emoji is typed
straight into the code instead.

Data tables (engine/data/) and event cards (events/) keep their own
emojis: each belongs to one entry there. (Wants and fears are the
exception: their emojis are named in emojis.py.) Comments and docstrings may show
emojis as examples.
"""

import ast
import re
from pathlib import Path

from engine import EMOJI

ROOT = Path(__file__).resolve().parent.parent
CHECKED = ["engine", "game", "playtester", "main.py", "playtest.py"]
SKIPPED = ROOT / "engine" / "data"

EMOJI_PATTERN = re.compile("[\U0001f000-\U0001faff☀-➿⬀-⯿⌀-⏿⤴⤵〰〽]")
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
    # Data tables may use the names too (wants and fears do), but not the list itself.
    data_tables = [file for file in sorted(SKIPPED.glob("*.py")) if file.name != "emojis.py"]
    code = "\n".join(file.read_text(encoding="utf-8") for file in [*python_files(), *data_tables])
    names = [name for name in vars(EMOJI) if name.isupper()]
    unused = [name for name in names if not re.search(rf"\bEMOJI\.{name}\b", code)]
    assert not unused, f"Unused in engine/data/emojis.py: {unused}"
