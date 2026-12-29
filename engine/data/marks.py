"""
Lasting marks (engine/marks.py): keep pushing a stat one way through what
the channel chooses and the level it settles back to moves with it.
"""

# Choices push most stats up in any life, so only what's above or below
# the usual push counts: this much is taken off each night.
TYPICAL_CHANGE_PER_DAY: dict[str, float] = {
    "happiness": 2.1,
    "social": 1.05,
    "intelligence": 0.5,
    "fitness": 0.35,
    "stress": -0.6,
}

# Past that, choices have to move a stat this far to move where it settles...
POINTS_TO_GET_MARK: dict[str, int] = {
    "happiness": 40,
    "social": 35,
    "intelligence": 20,
    "fitness": 20,
    "stress": 40,
}
# ...by this much each time...
MARK_SHIFT = 5
# ...and never further than this from normal, the good way...
MARK_SHIFT_MAX = 20
# ...or the harmful way (more stress, less of anything else). Kept small:
# a bad mark feeds itself (stress, meltdowns, more stress) and at 20 it
# cut lives nearly in half.
MARK_SHIFT_MAX_HARMFUL = 5
# Stats where a higher resting point is the harmful direction.
HARMFUL_WHEN_HIGH = ("stress",)

# The stats that can be marked, and what to say when the resting point
# goes up or down.
MARKS: dict[str, dict[str, str]] = {
    "happiness": {
        "up": "Looks on the bright side these days",
        "down": "A cloud that won't quite shift",
    },
    "social": {"up": "Part of the furniture at every do", "down": "Keeps themselves to themselves"},
    "intelligence": {"up": "A sharper mind", "down": "Gone a bit woolly"},
    "stress": {"up": "Permanently on edge", "down": "Hard to rattle"},
    "fitness": {"up": "Keeping fit is a habit now", "down": "At one with the sofa"},
}
