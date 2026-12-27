"""
Words and numbers for showing players that their choices matter
(engine/consequences.py).
"""

from .constants import JOB_FLAG

# Flags that are ordinary life, not a story: an event that only needs one
# of these isn't said to follow from the choice that gave it.
ORDINARY_FLAGS = {JOB_FLAG, "student"}

# Drawing the day's event: one that follows from an earlier choice is this
# many times as likely, and more so for every day since the last one that
# did, up to CONSEQUENCE_MAX_FACTOR.
CONSEQUENCE_FACTOR = 2.0
CONSEQUENCE_FACTOR_PER_QUIET_DAY = 0.5
CONSEQUENCE_MAX_FACTOR = 6.0

# After this many days with nothing from the past, the next event is one
# that follows from it, if there's one not seen in the last
# DAYS_TO_REPEAT_CONSEQUENCE days.
QUIET_DAYS_TO_GUARANTEE_CONSEQUENCE = 6
DAYS_TO_REPEAT_CONSEQUENCE = 30

# On the poll, under an option: it changes something however it goes, or
# some result of it can come back later.
STICKS_HINT = "Counts for something however it goes"
MAY_MATTER_HINT = "Could come back later"

# How to say who picked an option, before its label.
PICKED_BY = {
    "channel": "the channel chose",
    "fate": "fate chose",
    "chance": "nobody had a say, and it was",
}

# The hints on a result that matters later. They never say how.
BOOKED_HINT = "This isn't over. Something will come of it."
REMEMBERED_HINT = "This will be remembered."

# Big changes in a life, for the turning points: what to say, by the
# character's field and its new value.
LIFE_TURNS: dict[tuple[str, str], str] = {
    ("partner", "dating"): "found someone",
    ("partner", "married"): "got married",
    ("partner", "single"): "ended up single",
    ("living", "shared"): "moved into a shared place",
    ("living", "own_place"): "got a place of their own",
    ("living", "parents"): "moved back in with the parents",
}

# How much each thing counts when picking the turning points of a life.
SCORE_PER_LATER_EVENT = 2
SCORE_PER_BIG_CHANGE = 3
SCORE_PER_NATURAL_20_OR_1 = 1

# How many turning points the life story shows, and how many things that
# came of each.
TURNING_POINTS_SHOWN = 6
CONSEQUENCES_SHOWN = 3
