"""The card files themselves."""

import ast
from pathlib import Path

from engine.cards import condition_field_problems

EVENTS_FOLDER = Path(__file__).parent.parent / "events"


def test_no_field_is_written_twice():
    """Python keeps only the last of two, so the first is silently lost."""

    repeated = []
    for path in EVENTS_FOLDER.rglob("*.py"):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Dict):
                keys = [k.value for k in node.keys if isinstance(k, ast.Constant)]
                repeated += [(path.name, key) for key in set(keys) if keys.count(key) > 1]

    assert not repeated


def test_a_misplaced_condition_is_refused():
    """ "within_days" belongs inside a "happened" entry; beside it, the game crashed."""

    entry = {"event": "heist_the_crew", "within_days": 3}

    assert not condition_field_problems("here", {"happened": [entry]})
    assert condition_field_problems("here", {"happened": [entry], "within_days": 3})
