"""The card files themselves."""

import ast
from pathlib import Path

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
