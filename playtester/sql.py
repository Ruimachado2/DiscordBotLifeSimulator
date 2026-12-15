"""
The "sql" command: run your own query on the playtest database mid-game,
to see what the game has saved and how the tables fit together.

    sql                          list the tables and their columns
    sql SELECT * FROM character  run a query and show what came back

:game stands for the current game's id, so "WHERE game_id = :game" picks
this game's rows. Changes (UPDATE, INSERT, DELETE) are saved, like "set".
"""

import sqlite3
from collections.abc import Sequence

import database

from .output import WIDTH, bold, dim, yellow

# Longest a value is shown in a table before it's cut short.
CELL = 30


def sql_command(query: str) -> None:
    """Run the query typed after "sql", or list the tables if there's none."""

    if not query:
        show_tables()
        return

    with database.connect() as db:
        db.row_factory = sqlite3.Row
        try:
            cursor = db.execute(query, {"game": database.current_game()})
        except sqlite3.Error as error:
            raise ValueError(f"SQL error: {error}") from None
        rows = cursor.fetchall()
        columns = [c[0] for c in cursor.description or ()]
        changed = cursor.rowcount

    if not columns:
        print(dim(f"  Done: {changed} row(s) changed."))
    elif not rows:
        print(dim("  No rows."))
    elif len(rows) == 1 or _table_width(columns, rows) > WIDTH:
        show_rows_down(columns, rows)
    else:
        show_table(columns, rows)


def show_tables() -> None:
    """Every table and its columns: the starting point for writing queries."""

    with database.connect() as db:
        tables = [
            row[0]
            for row in db.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name"
            )
        ]
        for table in tables:
            count = db.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            columns = [row[1] for row in db.execute(f"PRAGMA table_info({table})")]
            print(bold(f"  {table}") + dim(f"  ({count} rows)"))
            print(dim("    " + ", ".join(columns)))
    print(dim(f"\n  Current game: {database.current_game()} (write :game in a query)"))


def _cell(value: object) -> str:
    text = "NULL" if value is None else str(value)
    return text if len(text) <= CELL else text[: CELL - 1] + "…"


def _table_width(columns: list[str], rows: Sequence[sqlite3.Row]) -> int:
    widths = [max(len(_cell(v)) for v in [c, *(r[i] for r in rows)]) for i, c in enumerate(columns)]
    return 2 + sum(widths) + 2 * (len(widths) - 1)


def show_table(columns: list[str], rows: Sequence[sqlite3.Row]) -> None:
    """Rows across the screen, one per line."""

    widths = [max(len(_cell(v)) for v in [c, *(r[i] for r in rows)]) for i, c in enumerate(columns)]
    print(bold("  " + "  ".join(c.ljust(w) for c, w in zip(columns, widths, strict=True))))
    print(dim("  " + "  ".join("-" * w for w in widths)))
    for row in rows:
        print("  " + "  ".join(_cell(v).ljust(w) for v, w in zip(row, widths, strict=True)))
    print(dim(f"  {len(rows)} row(s)"))


def show_rows_down(columns: list[str], rows: Sequence[sqlite3.Row]) -> None:
    """Each row as "column: value" lines, for one row or rows too wide to fit."""

    width = max(len(c) for c in columns)
    for number, row in enumerate(rows, 1):
        if len(rows) > 1:
            print(yellow(f"  -- row {number} --"))
        for column, value in zip(columns, row, strict=True):
            text = "NULL" if value is None else str(value)
            print(f"  {bold(column.ljust(width))}  {text}")
    print(dim(f"  {len(rows)} row(s)"))
