"""
Storytellers (engine/storyteller.py): who is telling this life, voted on
its first day. A storyteller changes how often trouble turns up.

    flag      teller_<id>, also a trait (traits.py) for the draw weights
    trouble   multiplies the chances of meltdowns, ambushes, freak
              mishaps and disasters spreading
    by_age    (optional) (from this age, trouble) steps, instead
"""

from typing import Any

STORYTELLER_CARD = "choose_storyteller"

STORYTELLERS: dict[str, dict[str, Any]] = {
    "teller_gentle": {"name": "Aunt Marjorie", "trouble": 0.5},
    "teller_usual": {"name": "The Town Clerk", "trouble": 1.0},
    "teller_chaos": {"name": "A Man With a Kazoo", "trouble": 1.8},
    "teller_slow_burn": {
        "name": "The Lighthouse Keeper",
        "trouble": 0.5,
        "by_age": [(30, 1.0), (50, 1.8)],
    },
}

# Each storyteller as a trait: these weights make some kinds of event rarer or
# likelier (0.5 is 50% likelier, -0.5 half as likely).
TROUBLE_CATEGORIES = ("disasters", "car", "house", "crisis", "inconveniences")
