"""
The Little Bracing Song Contest (events/song_contest/): which factions
send a jury to the final, and what their standing with the character is
worth in points (engine/song_contest.py).
"""

# The card where the juries call in.
JURY_CARD = "song_juries"

# Grizelda isn't here: she doesn't share a stage.
JURIES = [
    "neighbours",
    "council",
    "geese",
    "frogs",
    "vampires",
    "appliances",
    "gym_chads",
    "cult",
]

# Points by standing, from the best down: the first entry whose number the
# standing reaches. Below all of them it's nothing at all.
JURY_POINTS = [(8, 12), (4, 10), (1, 7), (0, 5), (-3, 2)]
JURY_POINTS_FROM_ENEMIES = 0
JURY_POINTS_MAX = JURY_POINTS[0][1]

# Every this many points above (or below) what strangers would give is +1
# (or -1) on the public vote, up to JURY_BONUS_MAX either way.
POINTS_TO_GET_ROLL_POINT = 6
JURY_BONUS_MAX = 4
