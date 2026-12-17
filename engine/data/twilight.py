"""
Health scares: what can happen overnight in old age (engine/twilight.py).
Each is (what players read, what it does). One is picked at random when
a scare happens; the chance is set in constants.py (SCARE_BASE_CHANCE...).
"""

from ..types import Changes

HEALTH_SCARES: list[tuple[str, Changes]] = [
    ("A fall on the stairs", {"health": -10, "stress": 3}),
    ("A bad chest that won't shift", {"health": -8}),
    ("A dizzy spell in the supermarket", {"health": -6, "happiness": -2}),
    ("The heart skips a beat (or three)", {"health": -12, "stress": 5}),
    ("Slipped on a rogue grape", {"health": -7, "happiness": -1}),
    ("A night of mysterious aches", {"health": -5, "stress": 2}),
]
