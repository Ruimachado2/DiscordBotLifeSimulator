"""
Voices in their head: now and then a stat or a side of the personality
butts in under the poll (data/voices.py). Some read the options truly,
some are confidently wrong, and some just talk. They never change a roll.
"""

import random

from .data.voices import VOICE_CHANCE, VOICES
from .modifiers import option_modifier, success_chance
from .options import meets_conditions, real_options
from .types import Character, Event, Modifier


def voice_line(
    event: Event, character: Character, omen_mods: list[Modifier] | None = None
) -> tuple[str, str] | None:
    """
    Today's interruption as (who, what they say), or None. The same for
    the whole poll, from the life's fate seed, the day and the event.
    """

    if event.get("no_vote"):
        return None

    rng = random.Random(f"{character.get('fate_seed', 0)}:{character['day']}:{event['id']}:voice")

    if rng.random() >= VOICE_CHANCE:
        return None

    options = real_options(event, character)

    # A town story's answer has no odds: no voice may rank or push those.
    known = [o for o in options if "answer" not in o]
    names: dict[str, str] = {}

    if known and len(known) == len(options):
        best = max(
            known, key=lambda o: success_chance(option_modifier(o, character, omen_mods or []))
        )
        names["best"] = best["label"]
        names["random"] = rng.choice(known)["label"]
        deadly = [o for o in known if o.get("deadly")]

        if deadly:
            names["deadly"] = rng.choice(deadly)["label"]

    choices: list[tuple[str, str]] = []

    for voice in VOICES.values():
        if not meets_conditions(voice["when"], character):
            continue

        lines = [line for line in voice["lines"] if _fits(line, names)]

        if lines:
            choices.append((f"{voice['emoji']} {voice['name']}", rng.choice(lines)))

    if not choices:
        return None

    who, line = rng.choice(choices)
    return who, line.format(**names)


def _fits(line: str, names: dict[str, str]) -> bool:
    """Can every option the line names be filled in today?"""

    return all(f"{{{key}}}" not in line or key in names for key in ("best", "deadly", "random"))
