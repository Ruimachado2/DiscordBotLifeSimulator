"""
The Order of the Left Spoon (events/society/): a secret society whose
manners nobody explains. Each meeting the channel tries some, and hears
one tut for each thing it got wrong. Three meetings, then the door shuts.
"""

import database

from .data.emojis import EMOJI
from .data.town_stories import DAYS_BETWEEN_MEETINGS, MANNERS, SOCIETY_INVITED, SOCIETY_MEETINGS
from .town_stories import book_story_card, hidden_answer
from .types import Character, DayReport


def tuts(manners: str, right: str) -> int:
    """How many of the three things differ."""

    return sum(a != b for a, b in zip(MANNERS[manners], MANNERS[right], strict=True))


def manners_tried() -> list[str]:
    """What the channel has tried at the meetings so far, in order."""

    return [
        manners
        for meeting in SOCIETY_MEETINGS
        for manners in MANNERS
        if database.has_happened(meeting, manners)
    ]


def fits_tuts(manners: str, character: Character) -> bool:
    """Could these be the right manners, going by the tuts heard so far?"""

    right = hidden_answer("society", character)
    return all(tuts(tried, manners) == tuts(tried, right) for tried in manners_tried())


def update_society(report: DayReport, character: Character) -> list[str]:
    """Book the next meeting, count today's tuts and tell the right manners once the door has shut."""

    if SOCIETY_INVITED in character["flags"]:
        waiting = [m for m in SOCIETY_MEETINGS if not database.has_happened(m)]

        if waiting:
            book_story_card(waiting[0], character, DAYS_BETWEEN_MEETINGS)

    option = report["option"]

    if option is None or "answer" not in option or option["category"] != "society":
        return []

    right = hidden_answer("society", character)
    count = tuts(option["answer"], right)

    if count == 0:
        return []

    news = [f"{EMOJI.TUT} The Order tuts **{'once' if count == 1 else f'{count} times'}**."]

    if SOCIETY_INVITED not in character["flags"]:
        news.append(f"{EMOJI.TUT} It was {', '.join(MANNERS[right])}, all along.")

    return news


def society_text(character: Character) -> str | None:
    """What has been tried, and the tuts it got (None when not invited)."""

    if SOCIETY_INVITED not in character["flags"]:
        return None

    right = hidden_answer("society", character)
    lines = [
        "**The Order of the Left Spoon**: get the manners right (hat, knocks, spoon hand) "
        "within three meetings. One tut for each thing that's wrong."
    ]
    lines += [
        f"• {', '.join(MANNERS[tried])}: {tuts(tried, right)} tut(s)" for tried in manners_tried()
    ]
    return "\n".join(lines)
