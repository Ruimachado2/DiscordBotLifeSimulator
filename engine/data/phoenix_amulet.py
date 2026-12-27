"""
The Phoenix Amulet (engine/phoenix_amulet.py has the rules): an item that
cheats death once, the way the phoenix rises from its own ashes. When a
character who owns it (PHOENIX_FLAG, a trait in data/traits.py) dies,
the amulet bursts into flame and they rise from the ashes with
PHOENIX_HEALTH health, but not quite the same: one of DEATH_COMEBACK,
picked at random among those that fit (a higher weight is likelier: the
creatures share about 40% of comebacks between them).

    (how they came back, what changes, weight)
    changes: "flags" (added; "mut_random" is a new mutation) and/or
    "form" (skipped if they're already that form, or away from home)
"""

from ..types import Sets

PHOENIX_FLAG = "item_phoenix_amulet"
PHOENIX_HEALTH = 40

DEATH_COMEBACK: list[tuple[str, Sets, int]] = [
    ("with something new growing on them", {"flags": ["mut_random"]}, 3),
    ("as a frog", {"form": "frog"}, 2),
    ("as a zombie", {"form": "zombie"}, 2),
    ("as a ghost", {"form": "ghost"}, 2),
    ("glowing faintly like embers, for ever", {"flags": ["phoenix_glow"]}, 3),
    ("with a voice from the other side in their head", {"flags": ["phoenix_whispers"]}, 3),
]
