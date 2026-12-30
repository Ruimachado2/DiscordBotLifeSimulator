"""
The shut door: one option of today's event that the character can't pick,
shown greyed out on the poll with what it would take. It lets the channel
see that stats, money and past choices matter.

Only plain things are shown (a stat, money, a job, an age, something
from the shop, a life experience, standing with a faction). If any part
of what's missing is a secret, the whole option stays hidden.
"""

import random
from typing import Any

from events import EVENTS

from .data.constants import JOB_FLAG, STATS
from .data.experiences import EXPERIENCES
from .data.factions import FACTIONS
from .data.traits import TRAITS
from .effects import money_cost
from .factions import reputation
from .options import meets_conditions
from .types import Character, Event, Option

STAT_WORDS = {"job_performance": "Job performance", "academics": "Academics"}


def _shop_flags() -> set[str]:
    """Every item and membership the shop sells: no secret that they exist."""

    flags: set[str] = set()

    for event in EVENTS:
        if event.get("shop"):
            for option in event["options"]:
                sets = option.get("sets") or {}
                flags.update(f for f in sets.get("flags", []) if f.startswith(("item_", "club_")))

    return flags


def _range_text(name: str, rule: dict[str, Any], value: int) -> str:
    if "min" in rule and value < rule["min"]:
        return f"{name} {rule['min']} or more (now {value})"

    return f"{name} {rule['max']} or less (now {value})"


def _flag_needs(flags: list[str], character: Character) -> list[str] | None:
    have = set(character.get("flags", []))
    shop = _shop_flags()
    needs: list[str] = []

    for flag in flags:
        if flag.startswith("-"):
            if flag[1:] in have:
                return None
        elif flag not in have:
            if flag == JOB_FLAG:
                needs.append("a job")
            elif flag in shop and flag in TRAITS:
                needs.append(f"the {TRAITS[flag]['name']}")
            else:
                return None

    return needs


def _needs(option: Option, character: Character) -> list[str] | None:
    """What the option is missing, in words. None if it has to stay secret."""

    needs: list[str] = []
    values: dict[str, Any] = dict(character)

    for field, rule in (option.get("conditions") or {}).items():
        if meets_conditions({field: rule}, character):
            continue

        if field == "flags":
            flag_needs = _flag_needs(rule, character)

            if flag_needs is None:
                return None

            needs += flag_needs
        elif field == "experiences":
            for experience in rule:
                if experience.startswith("-") or experience.startswith("been_"):
                    return None

                if meets_conditions({field: [experience]}, character):
                    continue

                needs.append(f"“{EXPERIENCES[experience]['name']}”")
        elif field == "rep":
            standing = reputation()

            for faction, limits in rule.items():
                if "min" in limits and standing[faction] < limits["min"]:
                    needs.append(
                        f"{FACTIONS[faction]['name']} standing {limits['min']} or more "
                        f"(now {standing[faction]})"
                    )
                elif "max" in limits and standing[faction] > limits["max"]:
                    return None
        elif (field in STATS or field == "age") and isinstance(rule, dict):
            # Nobody gets younger: a door that has closed for good isn't shown.
            if field == "age" and values[field] > rule.get("max", values[field]):
                return None

            name = STAT_WORDS.get(field, field.capitalize())
            needs.append(_range_text(name, rule, values[field]))
        else:
            return None

    cost = money_cost(option, character)

    if cost and character["money"] < cost:
        needs.append(f"{cost} money (now {character['money']})")

    return needs


def shut_door(event: Event, character: Character) -> tuple[Option, list[str]] | None:
    """
    The one shut option today's poll shows, and what it needs; None if
    there is none to show. The same for the whole poll.
    """

    if event.get("no_vote") or event.get("meltdown"):
        return None

    doors: list[tuple[Option, list[str]]] = []

    for option in event["options"]:
        # Town story answers are never hinted at.
        if "answer" in option:
            continue

        needs = _needs(option, character)

        if needs:
            doors.append((option, needs))

    if not doors:
        return None

    seed = f"{character.get('fate_seed', 0)}:{character['day']}:{event['id']}:door"
    return random.Random(seed).choice(doors)


def shut_door_text(needs: list[str]) -> str:
    return "Needs " + " and ".join(needs) + "."
