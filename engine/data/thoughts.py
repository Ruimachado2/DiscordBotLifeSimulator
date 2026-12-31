"""
Something on their mind (engine/thoughts.py): after a big day, a card
asks whether to dwell on it. Dwelling costs a little for a few days and
leaves a quirk for the rest of the life.

Each thought: trigger (a big change from crossovers.py, or
"extreme_failure" / "extreme_success"), card (in events/thoughts/),
and a think_<id> and quirk_<id> trait made from "cost" and "gain".
"""

from typing import Any

THOUGHT_CHANCE = 0.42
THOUGHT_DAYS = 4
QUIRKS_PER_LIFE = 3

THOUGHTS: dict[str, dict[str, Any]] = {
    "what_if": {
        "trigger": "extreme_failure",
        "thinking": "Replaying what went wrong",
        "quirk": "Checks everything twice",
        "cost": {"intelligence": -1, "social": -1},
        "gain": {"health": 2},
    },
    "golden": {
        "trigger": "extreme_success",
        "thinking": "Wondering if they're secretly brilliant",
        "quirk": "Believes in themselves",
        "cost": {"intelligence": -2},
        "gain": {"happiness": 1, "social": 1},
    },
    "who_am_i": {
        "trigger": "lost_job",
        "thinking": "Wondering what they're for",
        "quirk": "Knows their own worth",
        "cost": {"social": -1, "happiness": -1},
        "gain": {"job_performance": 2},
    },
    "that_week": {
        "trigger": "meltdown",
        "thinking": "Going back over the meltdown",
        "quirk": "Breathes before answering",
        "cost": {"social": -2},
        "gain": {"stress": 1, "social": 1},
    },
    "new_skin": {
        "trigger": "mutation",
        "thinking": "Looking at themselves in spoons",
        "quirk": "At home in their own skin",
        "cost": {"social": -2},
        "gain": {"happiness": 2},
    },
    "who_was_that": {
        "trigger": "form",
        "thinking": "Asking who they are now",
        "quirk": "Takes anything in their stride",
        "cost": {"intelligence": -1, "social": -1},
        "gain": {"health": 1, "happiness": 1},
    },
    "the_road": {
        "trigger": "home",
        "thinking": "Missing somewhere they've only just left",
        "quirk": "Has seen a bit of the world",
        "cost": {"happiness": -2},
        "gain": {"intelligence": 1, "social": 1},
    },
}


def thought_card(thought: str) -> str:
    return f"mind_{thought}"
