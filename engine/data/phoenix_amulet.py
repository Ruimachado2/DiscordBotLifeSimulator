"""
The Phoenix Amulet (engine/phoenix_amulet.py has the rules): an item that
cheats death once, the way the phoenix rises from its own ashes. When a
character who owns it (PHOENIX_FLAG, a trait in data/traits.py) dies,
the amulet bursts into flame and they rise from the ashes with
PHOENIX_HEALTH health, but not quite the same: one of DEATH_COMEBACK,
picked at random among those that fit.

    (how they came back, what changes)
    changes: "flags" (added; "mut_random" is a new mutation) and/or
    "form" (skipped if they're already that form, or away from home)
"""

from ..types import Sets

PHOENIX_FLAG = "item_phoenix_amulet"
PHOENIX_HEALTH = 40

DEATH_COMEBACK: list[tuple[str, Sets]] = [
    ("with something new growing on them", {"flags": ["mut_random"]}),
    ("as a frog", {"form": "frog"}),
    ("as a zombie", {"form": "zombie"}),
    ("glowing faintly like embers, for ever", {"flags": ["phoenix_glow"]}),
    ("with a voice from the other side in their head", {"flags": ["phoenix_whispers"]}),
]
