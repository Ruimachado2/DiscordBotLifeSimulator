"""
What the character is known for (engine/conduct.py): options marked
"conduct" say what kind of person picks them, and enough of the same kind
earn a name for it, a known_ trait (its effects are in traits.py).
"""

from ..types import ConductRule

# Each mark: the scale it moves, which way, and how the news puts it.
CONDUCT: dict[str, ConductRule] = {
    "honest": {"scale": "honesty", "step": 1, "word": "honest", "opposite": "shifty"},
    "shifty": {"scale": "honesty", "step": -1, "word": "shifty", "opposite": "honest"},
    "kind": {"scale": "kindness", "step": 1, "word": "kind", "opposite": "selfish"},
    "selfish": {
        "scale": "kindness",
        "step": -1,
        "word": "selfish",
        "opposite": "kind",
    },
}

# This many more choices of one kind than of its opposite earn the name...
CONDUCT_TO_BE_KNOWN = 4
# ...it's lost again when the lead drops to this...
CONDUCT_TO_BE_FORGOTTEN = 1
# ...and it never gets further ahead than this, so anyone can change.
CONDUCT_MAX = 6

# Rolls on marked options: easier when it's what they're known for (they're
# believed), harder when it's the opposite (nobody expects it).
IN_CHARACTER_BONUS = 1
OUT_OF_CHARACTER_PENALTY = -1
