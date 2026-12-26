"""
Portraits: the characters a server admin can give a picture with
/portrait. When the day's card features one who has a picture, the poll
shows it, and everyone who appears in a life is listed by /gallery.

A card features a character when any of these match:
    "placeholder": "rival"        the card's text uses {rival}
    "words": ["Pib"]              the card's text (or a poll option Pib
                                  adds) says "Pib" as a whole word
    "categories": ["demon"]       the card is in events/demon/
    "ambush": "geese"             the card is that hunter's ambush

    "id": {
        "title": "your rival",    who they are, shown after the name
        "emoji": "😈",
        "name": "Pib",            (optional) a fixed name; without one,
                                  the placeholder's current name is used
        ...one or more of the matches above
    }

The picture belongs to the character, not to one life: Pib keeps his
picture in every life, and the rival's picture is whoever the rival is.
A new character with a fixed name only needs a line here.
"""

from ..types import Portrait
from .cast import CAST
from .demon import DEMON_EMOJI, DEMON_NAME
from .wanted import HUNTERS

# In the order the poll picks a picture when a card features several.
PORTRAITS: dict[str, Portrait] = {
    "pib": {
        "name": DEMON_NAME,
        "title": "the mischievous demon",
        "emoji": DEMON_EMOJI,
        "words": [DEMON_NAME],
        "categories": ["demon"],
    },
    "grizelda": {
        "name": "Grizelda",
        "title": "the stone goddess",
        "emoji": "🗿",
        "words": ["Grizelda"],
        "categories": ["altar"],
    },
    "witch": {"title": "the witch", "emoji": "🧹", "placeholder": "witch"},
    "crumbles": {
        "name": "Crumbles",
        "title": "the sentient toaster",
        "emoji": "🍞",
        "words": ["Crumbles"],
        "categories": ["sentient_toaster"],
    },
    # The recurring cast (data/cast.py), named afresh each life.
    **{
        role: {"title": f"your {info['title']}", "emoji": info["emoji"], "placeholder": role}
        for role, info in CAST.items()
    },
    "partner": {"title": "your partner", "emoji": "💞", "placeholder": "partner"},
    "lover": {"title": "your lover", "emoji": "💋", "placeholder": "lover"},
    "child": {"title": "your child", "emoji": "🧒", "placeholder": "child"},
    "pet": {"title": "your pet", "emoji": "🐾", "placeholder": "pet"},
    "friend": {"title": "your best friend", "emoji": "🤝", "placeholder": "friend"},
    "hench": {
        "title": "your henchperson",
        "emoji": "🦹",
        "placeholder": "hench",
        "categories": ["henchperson"],
    },
    # Hunters (data/wanted.py), on their own ambush cards.
    **{
        f"hunter_{hunter}": {
            "name": info["name"],
            "title": "hunting you",
            "emoji": info["emoji"],
            "ambush": hunter,
        }
        for hunter, info in HUNTERS.items()
    },
}
