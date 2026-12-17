"""
The henchperson (engine/henchperson.py has the rules): someone hired
through /activity to take the fall, like Spelunky's hired hands.

While the character has one ("has_henchperson", a trait with their
wages in data/traits.py), a failure or a natural 1 hits the henchperson
instead: only the option's costs happen, and every time they lose a
point of loyalty. At 0 they quit, taking MONEY_HENCH_TAKES_ON_QUITTING money with them. A
natural 1 on a deadly option kills the henchperson instead of the
character.

Cards change loyalty with the flags HENCH_LOYALTY_UP and
HENCH_LOYALTY_DOWN (they're turned into loyalty, not kept), and fire
them with "-has_henchperson".
"""

HENCH_FLAG = "has_henchperson"
HENCH_LOYALTY_UP = "hench_loyalty_up"
HENCH_LOYALTY_DOWN = "hench_loyalty_down"

# Loyalty when hired, and the most it can reach.
HENCH_STARTING_LOYALTY = 3
HENCH_LOYALTY_MAX = 6

# The petty cash a henchperson takes when they quit.
MONEY_HENCH_TAKES_ON_QUITTING = 15

HENCH_NAMES = [
    "Gary",
    "Big Sue",
    "Kevin the Intern",
    "Tiny",
    "Mrs Pepperpot",
    "Dave Two",
    "Barnaby",
    "Igor (no relation)",
    "Shannon",
    "Colin",
]
