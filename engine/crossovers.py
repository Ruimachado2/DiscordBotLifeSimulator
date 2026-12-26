"""
Crossovers (data/crossovers.py): the game's systems meeting. Two states
together can change rolls (a werewolf frightens the pets) and what gets
drawn (mutants go viral), and a big change today can make someone react
tomorrow with a card from events/reactions/.
"""

import random

import database
from events import EVENTS

from .cast import FEATURED
from .conditional_stats import has_job
from .data.crossovers import CROSSOVERS, REACTION_CHANCE, REACTION_TRIGGERS
from .data.places import HOME, PLACES
from .names import fill_text, name_values
from .options import meets_conditions
from .stages import fits_age, fits_form
from .types import Character, Crossover, DayReport, Modifier, Option

# The reaction cards for each trigger.
REACTIONS: dict[str, list[str]] = {
    trigger: [e["id"] for e in EVENTS if e.get("reaction") == trigger]
    for trigger in REACTION_TRIGGERS
}


def active_crossovers(character: Character) -> list[tuple[str, Crossover]]:
    """The crossovers whose conditions the character meets right now."""

    return [
        (crossover_id, crossover)
        for crossover_id, crossover in CROSSOVERS.items()
        if meets_conditions(crossover["when"], character)
    ]


def is_about(crossover: Crossover, option: Option) -> bool:
    """Is this option one the crossover's bonus is for?"""

    targets = ("categories", "featuring", "checks")

    if not any(key in crossover for key in targets):
        return True

    return (
        option.get("category") in crossover.get("categories", [])
        or crossover.get("featuring") in FEATURED.get(option.get("event_id", ""), set())
        or any(stat in option.get("checks", {}) for stat in crossover.get("checks", []))
    )


def crossover_modifiers(option: Option, character: Character) -> list[Modifier]:
    """The crossover bonuses (and penalties) on this option's roll."""

    found = [
        crossover
        for _, crossover in active_crossovers(character)
        if crossover.get("bonus") and is_about(crossover, option)
    ]

    if not found:
        return []

    values = name_values(character)
    return [(fill_text(crossover["name"], values), crossover["bonus"]) for crossover in found]


def crossover_weights(character: Character) -> dict[str, float]:
    """
    How much likelier the active crossovers make each category. Worked
    out once per draw: checking every crossover for every event is slow.
    """

    weights: dict[str, float] = {}

    for _, crossover in active_crossovers(character):
        for category, multiplier in crossover.get("weights", {}).items():
            weights[category] = weights.get(category, 1) * multiplier

    return weights


# -----------------------------------
# REACTIONS
# -----------------------------------


def reaction_triggers(report: DayReport, character_after: Character) -> list[str]:
    """The big changes today that people could react to, in REACTION_TRIGGERS order."""

    character_before = report["character_before"]
    gained = set(character_after["flags"]) - set(character_before["flags"])
    happened = {
        "mutation": any(flag.startswith("mut_") for flag in gained),
        "form": character_after["form"] != character_before["form"],
        "gone_mad": "gone_mad" in gained,
        "depressed": report["depression"] == "started",
        "meltdown": bool(report["event"].get("meltdown")),
        # Leaving to study isn't losing it.
        "lost_job": has_job(character_before)
        and not has_job(character_after)
        and "student" not in character_after["flags"],
        "lover": character_after["lovers"] > character_before["lovers"],
        "home": character_before["place"] != HOME
        and character_after["place"] == HOME
        and not PLACES[character_before["place"]].get("in_their_head"),
    }

    return [trigger for trigger in REACTION_TRIGGERS if happened[trigger]]


def reaction_card(trigger: str, character: Character) -> str | None:
    """A reaction card for this trigger that fits the character now, if any."""

    fitting = [
        event
        for event in EVENTS
        if event["id"] in REACTIONS[trigger]
        and fits_form(event, character)
        and fits_age(event, character["age"])
        and meets_conditions(event.get("conditions"), character)
    ]

    return random.choice(fitting)["id"] if fitting else None


def book_reaction(report: DayReport, character_after: Character) -> str | None:
    """
    Maybe book someone's reaction to today's big change for tomorrow
    (after is the character on the new day). Returns the card's id.
    """

    triggers = reaction_triggers(report, character_after)

    if not triggers or random.random() >= REACTION_CHANCE:
        return None

    for trigger in triggers:
        card = reaction_card(trigger, character_after)

        if card:
            database.schedule_event(card, character_after["day"])
            report["scheduled"].append((card, character_after["day"]))
            return card

    return None
