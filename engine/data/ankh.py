"""
The Ankh (engine/ankh.py has the rules): an item that cheats death
once, like Spelunky's ankh. When a character who owns it ("item_ankh",
a trait in data/traits.py) dies, the Ankh crumbles and they come back
with ANKH_HEALTH health, but not quite the same: one of COMEBACKS,
picked at random among those that fit.

    (how they came back, what changes)
    changes: "flags" (added; "mut_random" is a new mutation) and/or
    "form" (skipped if they're already that form, or away from home)
"""

from ..types import Sets

ANKH_FLAG = "item_ankh"
ANKH_HEALTH = 40

COMEBACKS: list[tuple[str, Sets]] = [
    ("with something new growing on them", {"flags": ["mut_random"]}),
    ("as a frog", {"form": "frog"}),
    ("as a zombie", {"form": "zombie"}),
    ("glowing faintly, for ever", {"flags": ["ankh_glow"]}),
    ("with a voice from the other side in their head", {"flags": ["ankh_whispers"]}),
]
