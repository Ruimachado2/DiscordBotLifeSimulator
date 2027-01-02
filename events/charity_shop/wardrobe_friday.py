# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   thrift_heavy_wardrobe [charity_shop/heavy_wardrobe.py]: take_it_apart_first on extreme failure (in 1 to 4 days)
# --- End of story links ---

# Follows the wardrobe that couldn't be put back together.

EVENT = {
    "id": "thrift_wardrobe_friday",
    "stages": ["young_adult", "adult", "senior"],
    "after": {
        "event": "thrift_heavy_wardrobe",
        "option": "take_it_apart_first",
        "outcome": "critical_failure",
        "in_days": [1, 4],
    },
    "once": True,
    "title": "The Wardrobe Man Comes on Friday",
    "description": "A very small man in his best coat has come to the charity shop to visit the wardrobe he gave away. It is still in several pieces at the top of the stairs.",
    "options": [
        {
            "label": "Rebuild it while he waits",
            "description": "Keep him talking.",
            "critical_success": "It goes together in minutes. He's so happy he pays you back every penny of the damage and more.",
            "success": "It stands. He pats it and goes home content.",
            "mild_success": "It stands, as long as nobody looks at it.",
            "mild_failure": "He hands you a screw you've never seen before.",
            "failure": "A door swings off and lands on his hat.",
            "critical_failure": "It collapses as he bows to it, and you pay for his flattened hat.",
            "effects": {"happiness": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Say it has gone to a good home",
            "description": "Technically it's gone everywhere.",
            "critical_success": "He's delighted and asks you to pass on his best wishes to the family.",
            "success": "He wipes away a tear and leaves.",
            "mild_success": "He believes you, but would like the address.",
            "mild_failure": "He spots the door with his initials carved on it.",
            "failure": "He asks the manageress, who says 'upstairs'.",
            "critical_failure": "He reports a stolen wardrobe, and you're the description.",
            "effects": {"stress": "-S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Make him a cup of tea and own up",
            "conduct": "honest",
            "description": "The whole sorry tale.",
            "critical_success": "He laughs until he wheezes. It fell to bits on him twice. He insists on buying you lunch.",
            "success": "He takes it very well and keeps one door knob to remember it by.",
            "mild_success": "He forgives you a little at a time.",
            "mild_failure": "He goes very quiet into his tea.",
            "failure": "He tells you, for a very long time, that it was his grandmother's.",
            "critical_failure": "He brings the rest of the family to look.",
            "effects": {"social": "+M", "stress": "-S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
