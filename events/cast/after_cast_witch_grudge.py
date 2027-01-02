# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_witch_grudge [cast/witch_grudge.py]: hide_behind_a_mirror on a win (in 2 to 8 days)
# --- End of story links ---

# Follows cast_witch_grudge, when "hide_behind_a_mirror" went well.

EVENT = {
    "id": "after_cast_witch_grudge",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "cast_witch_grudge",
        "option": "hide_behind_a_mirror",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"cast": {"witch": {"max": -2}}, "form": "human"},
    "title": "Something in the Mirror",
    "description": "You held up a mirror to Old Agnes Nettle and her spell never got you. But the mirror hasn't been right since. This morning **your reflection waved first**.",
    "options": [
        {
            "label": "Cover it with a tea towel",
            "description": "Out of sight, out of mind.",
            "critical_success": "Under the towel you hear a small apology, and by morning it's an ordinary mirror with an unusually good shine.",
            "success": "It stays quiet. You've had worse housemates.",
            "mild_success": "It hums under the towel, but softly.",
            "mild_failure": "The towel is handed back to you, folded.",
            "failure": "Your reflection appears in the kettle instead.",
            "critical_failure": "Every shiny thing you own now waves.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Make friends with it",
            "description": "Wave back.",
            "critical_success": "It turns out to be splendid company, and tells you exactly which shirt suits you. People notice.",
            "success": "A nice chat every morning. You start the day smiling.",
            "mild_success": "It copies you a second late, which is fun for a while.",
            "mild_failure": "It's very critical of your hair.",
            "failure": "It borrows your confidence and doesn't give it back.",
            "critical_failure": "It winks at your neighbours through the window, and you get the blame.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "checks": {"social": 1},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Return it to the witch",
            "description": "It's her magic in there.",
            "critical_success": "Old Agnes Nettle is touched by your honesty and gives you a purse of old coins for your trouble.",
            "success": "She takes it with a gruff nod. That's practically a hug.",
            "mild_success": "She takes it, and complains about the fingerprints.",
            "mild_failure": "She says you broke it and wants a new one.",
            "failure": "She hangs it facing your front window.",
            "critical_failure": "She drops it, blames you, and sends a bill written in green ink.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 20},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
