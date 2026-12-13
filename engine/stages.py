"""
Life stages and forms: which stage an age is in, how fast it passes,
and which events a stage or form allows.
"""

from .data.constants import STAGES
from .data.forms import FORMS
from .types import Character, Event, Form, Stage


def stage_of(age: int) -> Stage:
    """The life stage this age is in."""

    current = STAGES[0]

    for stage in STAGES:
        if age >= stage[2]:
            current = stage

    return current


def days_per_year(age: int) -> int:
    return stage_of(age).days_per_year


def stage_name(age: int) -> str:
    return stage_of(age).name


def ageing_text() -> str:
    """How fast each stage ages, e.g. for log headers."""

    return ", ".join(f"{stage.name} {stage.days_per_year} days/year" for stage in STAGES)


def form_of(character: Character) -> Form:
    return FORMS.get(character.get("form", "human"), FORMS["human"])


def fits_form(event: Event, character: Character) -> bool:
    """
    Can the event happen in the character's current form? Events that
    list "forms" happen only in those. Others happen in any form except
    one marked own_events_only (the frog).
    """

    form = character.get("form", "human")

    if "forms" in event:
        return form in event["forms"]

    return not FORMS[form].get("own_events_only")


def fits_age(event: Event, age: int) -> bool:
    """Is the character in one of the event's stages (and age limits)?"""

    stages = event.get("stages")

    if stages and stage_of(age).id not in stages:
        return False

    return event.get("min_age", 0) <= age <= event.get("max_age", 999)
