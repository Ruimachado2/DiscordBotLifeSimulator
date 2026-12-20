"""
Life experiences: things that have happened to the character and stay
true for the rest of the life, such as learning to drive. They are only
a record: they never change rolls, stats or draws. Cards give one with
{"experiences": ["driving"]} in their sets, and need one (or its
absence) with {"experiences": ["driving"]} or ["-driving"] in their
conditions. The card checker refuses ids that aren't listed here.

name     what players see on the character sheet ("Can drive")
emoji    shown beside it
gained   the line in the day's results when it's gained
lost     the line when a card takes it away ("-driving" in sets)
"""

from ..types import Experience

EXPERIENCES: dict[str, Experience] = {
    "driving": {
        "name": "Can drive",
        "emoji": "🚗",
        "gained": "Learned to drive",
        "lost": "Lost their driving licence",
    },
    "ran_a_10k": {
        "name": "Has run a 10K",
        "emoji": "🏅",
        "gained": "Finished the charity 10K",
        "lost": "Forgot how to run entirely",
    },
}
