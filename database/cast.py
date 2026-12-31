"""
The recurring cast (a rival, a neighbour, a mentor, an ex): their names,
how they feel about the character, and whether the character has met
them. met is 0 (not yet), 1 (met) or -1 (gone for good).
"""

from .connection import connect, copy_named_rows, current_game, remembered


@remembered(copy_named_rows)
def get_cast():
    """Everyone in the cast, as {role: {"name", "opinion", "met"}}."""

    with connect() as db:
        rows = db.execute(
            "SELECT role, name, opinion, met FROM cast_members WHERE game_id = ?",
            (current_game(),),
        ).fetchall()

    return {
        role: {"name": name, "opinion": opinion, "met": met} for role, name, opinion, met in rows
    }


def save_person(role, name, opinion, met):
    with connect() as db:
        db.execute(
            """
            INSERT OR REPLACE INTO cast_members (game_id, role, name, opinion, met)
            VALUES (?, ?, ?, ?, ?)
            """,
            (current_game(), role, name, opinion, met),
        )
