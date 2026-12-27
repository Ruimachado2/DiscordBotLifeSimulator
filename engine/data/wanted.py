"""
Wanted: people the character has wronged, who now hunt them for the
rest of the life (engine/wanted.py has the rules), like an angry
shopkeeper waiting at the exit.

A card makes the character wanted with a flag in its sets:
{"flags": ["wanted_shopkeeper"]}. The flag is a trait (data/traits.py),
so being hunted shows in the status and changes some rolls. While it's
set, the day's event may be an ambush instead: a card with
"ambush": "<hunter id>" in events/wanted/. Every ambush the character
survives makes the next one likelier (the hunter brings friends). An
ambush card always has a way to clear the flag ("-wanted_<id>").

    "id": {
        "name": "Shown to players",
        "emoji": "...",
        "closes": "shop",   # (optional) a menu they keep you out of
        "closed_text": "Why the menu is closed",
        "easier_to_find": {"flag": 0.1},  # added to the ambush chance
    }
"""

from ..types import Hunter

HUNTERS: dict[str, Hunter] = {
    # The self-checkout thief (events/wanted/shoplift_self_checkout.py).
    "shopkeeper": {
        "name": "The Shopkeeper",
        "easier_to_find": {"mood_going_viral": 0.15},
        "emoji": "🛒",
        "closes": "shop",
        "closed_text": "🛒 The shopkeeper is waiting behind the till with a very large stick. No shopping until you're no longer wanted.",
    },
    # The council's own heavies, after the rude mural or an ignored eviction notice.
    "bailiffs": {
        "name": "The Bailiffs",
        "easier_to_find": {"mood_going_viral": 0.15},
        "emoji": "📋",
    },
    # The Cult of the Lesser Llama, after their sacred llama went missing.
    "cult": {
        "name": "The Llama Cultists",
        "emoji": "🦙",
        # A famous face is hard to hide.
        "easier_to_find": {"signed_rockstar": 0.1, "mood_going_viral": 0.15},
    },
    # The college librarians, after the 1994 library fine
    # (events/college/library_fine.py).
    "librarians": {
        "name": "The Librarians",
        "easier_to_find": {"mood_going_viral": 0.15},
        "emoji": "📚",
    },
    # The geese, after the bread.
    "geese": {
        "name": "The Geese",
        "easier_to_find": {"mood_going_viral": 0.15},
        "emoji": "🪿",
    },
    # The governor of Little Bracing Open Prison, after the tunnel
    # (events/open_prison/tunnel_night.py).
    "governor": {
        "name": "Governor Thrupp",
        "easier_to_find": {"mood_going_viral": 0.15},
        "emoji": "🧺",
    },
}

# "-wanted_any" in a card's sets calls every hunter off at once.
CLEAR_ANY_WANTED_FLAG = "wanted_any"

# The chance (0 to 1) that a hunter ambushes on a given day: AMBUSH_BASE_CHANCE,
# plus AMBUSH_CHANCE_PER_ESCAPE for every ambush by them already survived in this
# life, up to AMBUSH_MAX_CHANCE. With several hunters, each rolls in turn.
AMBUSH_BASE_CHANCE = 0.15
AMBUSH_CHANCE_PER_ESCAPE = 0.1
AMBUSH_MAX_CHANCE = 0.6

# Wanted by this many hunters at once unlocks Most Wanted.
HUNTERS_TO_GET_MOST_WANTED = 3
