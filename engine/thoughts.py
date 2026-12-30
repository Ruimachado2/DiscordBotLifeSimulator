"""
Something on their mind (data/thoughts.py): after a big day a card may
ask whether to dwell on it. Dwelling costs a little for a few days, then
leaves a quirk for the rest of the life.
"""

import random

import database

from .crossovers import reaction_triggers
from .data.constants import CRITICAL_FAILURE, CRITICAL_SUCCESS
from .data.emojis import EMOJI
from .data.thoughts import QUIRKS_PER_LIFE, THOUGHT_CHANCE, THOUGHT_DAYS, THOUGHTS, thought_card
from .effects import apply_flag_changes
from .types import Character, DayReport


def _todays_triggers(report: DayReport, character_after: Character) -> list[str]:
    triggers = list(reaction_triggers(report, character_after))
    result = report["result"]

    if result and result["level"] == CRITICAL_FAILURE:
        triggers.append("extreme_failure")
    elif result and result["level"] == CRITICAL_SUCCESS:
        triggers.append("extreme_success")

    return triggers


def _finish(character: Character) -> list[str]:
    """Thoughts whose days are up turn into quirks."""

    news: list[str] = []
    days = database.get_thought_days()
    flags = list(character["flags"])

    for thought, data in THOUGHTS.items():
        flag = f"think_{thought}"

        if flag not in flags:
            continue

        if flag not in days:
            database.set_thought(flag, character["day"] + THOUGHT_DAYS - 1)
        elif character["day"] > days[flag]:
            flags = apply_flag_changes(flags, [f"-{flag}", f"quirk_{thought}"])
            database.set_character(flags=flags)
            database.drop_thought(flag)
            news.append(
                f"{EMOJI.THOUGHT} They've made up their mind. New quirk: **{data['quirk']}**."
            )

    return news


def update_thoughts(report: DayReport, character_after: Character) -> list[str]:
    """
    A new day: finish thoughts that are done, and maybe book a card about
    today's big moment. Returns news for the results.
    """

    news = _finish(character_after)
    flags = database.get_character()["flags"]

    busy = any(f.startswith("think_") for f in flags) or any(
        event_id.startswith("mind_") for event_id, _ in database.get_scheduled()
    )

    if busy or sum(f.startswith("quirk_") for f in flags) >= QUIRKS_PER_LIFE:
        return news

    fitting = [
        thought
        for trigger in _todays_triggers(report, character_after)
        for thought, data in THOUGHTS.items()
        if data["trigger"] == trigger
        # Once a life each, whether they dwelt on it or not.
        and f"quirk_{thought}" not in flags
        and not database.count_events([thought_card(thought)])
    ]

    if fitting and random.random() < THOUGHT_CHANCE:
        card = thought_card(fitting[0])
        database.schedule_event(card, character_after["day"])
        report["scheduled"].append((card, character_after["day"]))

    return news
