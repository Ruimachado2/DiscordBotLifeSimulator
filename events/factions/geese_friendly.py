# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_faction_geese_friendly [factions/after_faction_geese_friendly.py]: kneel_and_accept_the_sash on a loss (in 2 to 8 days)
# --- End of story links ---

# Friendly visit: the geese like the character.

EVENT = {
    "id": "faction_geese_friendly",
    "title": "An Honour from the Geese",
    "description": "A procession of geese arrives at your door. The one at the front carries a sash on a cushion, and the one at the back carries a second cushion in case of accidents.\n\nThe Assembly has voted. You are to be honoured.",
    "faction": "geese",
    "conditions": {"rep": {"geese": {"min": 4}}},
    "weight": 2,
    "options": [
        {
            "label": "Kneel and accept the sash",
            "description": "Do it properly.",
            "critical_success": "The finest ceremony in living memory. Geese will step aside for you in the street for years, and there's a purse of old coins under the cushion.",
            "success": "The sash goes on. It suits you. The honking is deafening and very kind.",
            "mild_success": "The sash is a bit small, but you wear it with pride.",
            "mild_failure": "You kneel in something.",
            "failure": "You stand up too soon and the sash-bearer goes flying.",
            "critical_failure": "You sneeze directly into the Assembly's eldest member.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Ask for a favour instead",
            "description": "A sash won't pay for anything.",
            "critical_success": "They think it very practical. A goose returns with every coin ever dropped down the drain by the bakery.",
            "success": "They grant it: a fair sum, counted out twice.",
            "mild_success": "They offer a small bag of coins and a slightly hurt look.",
            "mild_failure": "They offer bread. Old bread.",
            "failure": "They take the sash back while they think about it.",
            "critical_failure": "They're dreadfully wounded and march off in silence.",
            "conduct": "selfish",
            "effects": {"money": "+L"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"rep": {"geese": "-2"}},
        },
        {
            "label": "Invite them all in for tea",
            "description": "Is there room? There is not.",
            "critical_success": "Forty geese take tea without breaking a single cup. They leave the place cleaner than they found it.",
            "success": "A crowded, cheerful afternoon. They'll speak of your hospitality.",
            "mild_success": "They're delighted, and stay far too long.",
            "mild_failure": "The sofa will never be the same.",
            "failure": "They eat every crumb in the building and ask what's for supper.",
            "critical_failure": "Somebody mentions stuffing. It was you. The afternoon ends badly.",
            "conduct": "kind",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": "-S"},
            "sets": {"rep": {"geese": "+2"}},
        },
    ],
}
