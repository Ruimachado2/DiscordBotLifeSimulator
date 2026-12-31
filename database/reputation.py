"""The character's standing with each faction, for the current life."""

from .connection import connect, current_game, remembered


@remembered(dict)
def get_reputation():
    """{faction: standing} for the factions the character has dealt with."""

    with connect() as db:
        rows = db.execute(
            "SELECT faction, standing FROM reputation WHERE game_id = ?",
            (current_game(),),
        ).fetchall()

    return dict(rows)


def set_reputation(faction, standing):
    """Save the character's standing with a faction."""

    with connect() as db:
        db.execute(
            """
            INSERT INTO reputation (game_id, faction, standing) VALUES (?, ?, ?)
            ON CONFLICT (game_id, faction) DO UPDATE SET standing = excluded.standing
            """,
            (current_game(), faction, standing),
        )
