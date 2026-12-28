"""
The treasure map (events/treasure_map/): four quarters turn up in different
events, each with a line about the place. Any three point to one place,
and then the channel votes on where to dig.
"""

from .data.emojis import EMOJI
from .data.town_stories import (
    DIG_SITES,
    MAP_PIECE_PREFIX,
    MAP_PIECES,
    PIECES_TO_READ_THE_MAP,
    TREASURE_DIG,
    TREASURE_HUNTER,
)
from .town_stories import book_story_card, hidden_answer
from .types import Character, DayReport


def pieces_found(character: Character) -> list[str]:
    return [piece for piece in MAP_PIECES if f"{MAP_PIECE_PREFIX}{piece}" in character["flags"]]


def map_line(piece: str, character: Character) -> str:
    """What this quarter of the map says. It's always true."""

    _, facts = DIG_SITES[hidden_answer("treasure_map", character)]
    return MAP_PIECES[piece][facts[list(MAP_PIECES).index(piece)]][1]


def fits_map(site: str, character: Character) -> bool:
    """Could the treasure be here, going by the pieces found?"""

    here, there = DIG_SITES[site][1], DIG_SITES[hidden_answer("treasure_map", character)][1]
    return all(
        here[index] == there[index]
        for index, piece in enumerate(MAP_PIECES)
        if piece in pieces_found(character)
    )


def update_treasure_map(report: DayReport, character: Character) -> list[str]:
    """Read out a new piece, book the dig after the third, and say where it was."""

    if report["event"]["id"] == TREASURE_DIG:
        name, _ = DIG_SITES[hidden_answer("treasure_map", character)]
        return [f"{EMOJI.MAP} The treasure was at **{name}**."] if report["result"] else []

    before = pieces_found(report["character_before"])
    found = pieces_found(character)
    news = [
        f'{EMOJI.MAP} The {piece} quarter of the map says: *"{map_line(piece, character)}"* '
        f"({len(found)} of {PIECES_TO_READ_THE_MAP} needed)"
        for piece in found
        if piece not in before
    ]

    if TREASURE_HUNTER in character["flags"] and len(found) >= PIECES_TO_READ_THE_MAP:
        book_story_card(TREASURE_DIG, character, in_days=1)

    return news


def treasure_map_text(character: Character) -> str | None:
    """The map so far, and what's true of each place (None without a map)."""

    if TREASURE_HUNTER not in character["flags"]:
        return None

    lines = ["**The Treasure Map**"]
    lines += [f"• *{map_line(piece, character)}*" for piece in pieces_found(character)]
    lines += ["", "**Places it could be**"]

    for name, facts in DIG_SITES.values():
        words = [MAP_PIECES[piece][fact][0] for piece, fact in zip(MAP_PIECES, facts, strict=True)]
        lines.append(f"{name[0].upper()}{name[1:]}: {', '.join(words)}")

    return "\n".join(lines)
