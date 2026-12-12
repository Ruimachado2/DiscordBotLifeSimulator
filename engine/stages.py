"""
Life stages and forms: which stage an age is in, how fast it passes,
and which events a stage or form allows.
"""

from .data.forms import FORMS
from .data.constants import STAGES


def stage_of(age):
    """The life stage (id, name, first age, days per year, money scale)."""

    current = STAGES[0]

    for stage in STAGES:
        if age >= stage[2]:
            current = stage

    return current


def days_per_year(age):
    return stage_of(age)[3]


def stage_name(age):
    return stage_of(age)[1]


def ageing_text():
    """How fast each stage ages, e.g. for log headers."""

    return ", ".join(
        f"{name} {days} days/year" for _, name, _, days, _ in STAGES
    )


def form_of(character):
    return FORMS.get(character.get("form", "human"), FORMS["human"])


def fits_form(event, character):
    """
    Can the event happen in the character's current form? Events that
    list "forms" happen only in those. Others happen in any form except
    one marked own_events_only (the frog).
    """

    form = character.get("form", "human")

    if "forms" in event:
        return form in event["forms"]

    return not FORMS[form].get("own_events_only")


def fits_age(event, age):
    """Is the character in one of the event's stages (and age limits)?"""

    stages = event.get("stages")

    if stages and stage_of(age)[0] not in stages:
        return False

    return event.get("min_age", 0) <= age <= event.get("max_age", 999)
