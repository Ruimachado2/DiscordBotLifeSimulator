"""
Everything the channel is working out at the moment, in one place: the
case file (/casefile) and the poll of a story's own cards.
"""

from .impostor import impostor_text
from .mystery import fits_clues, mystery_ending, mystery_text
from .society import fits_tuts, society_text
from .treasure_map import fits_map, treasure_map_text
from .types import Character, Event, Option
from .wager import breaks_wager, wager_text

# What each story says so far, by its cards' category.
STORY_TEXTS = {
    "mystery": mystery_text,
    "impostor": impostor_text,
    "treasure_map": treasure_map_text,
    "society": society_text,
    "wager": wager_text,
}

# Whether an answer fits what's been found out, by category.
FITS = {"mystery": fits_clues, "treasure_map": fits_map, "society": fits_tuts}


def poll_case_file(event: Event, character: Character) -> str | None:
    """What the channel knows, on a poll where it's needed."""

    text = STORY_TEXTS.get(event["category"])
    return text(character) if text else None


def case_files(character: Character) -> list[str]:
    """Every story still open, and how the town mystery ended once it's over."""

    texts = [text(character) for text in STORY_TEXTS.values()]

    if not mystery_text(character):
        texts.append(mystery_ending(character))

    return [text for text in texts if text]


def makes_sense(option: Option, character: Character) -> bool:
    """
    Would someone who reads the case file pick this? For simulated voters:
    no answers the clues rule out, and nothing that loses the wager.
    """

    if breaks_wager(option, character):
        return False

    fits = FITS.get(option.get("category", ""))
    return fits is None or "answer" not in option or fits(option["answer"], character)
