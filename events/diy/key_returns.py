# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   diy_key_cutting [diy/key_cutting.py]: drop_it_down_a_drain on high failure (in 1 to 4 days)
# --- End of story links ---

# The key would like to open something.

EVENT = {
    "id": "diy_key_returns",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Key on the Mat",
    "after": {
        "event": "diy_key_cutting",
        "option": "drop_it_down_a_drain",
        "outcome": "failure",
        "in_days": [1, 4],
    },
    "description": "The key you dropped down the drain was waiting on your doormat. You've stepped round it for days. This morning it's standing up on end, pointing at next door's shed.",
    "options": [
        {
            "label": "See what it wants",
            "description": "One door. Just the one.",
            "critical_success": "Inside is everything the street ever lost, and a grateful street pays you to hand it back.",
            "success": "You find your own long-lost umbrella. The key lies down, satisfied.",
            "mild_success": "The shed is empty. The key seems to think you missed something.",
            "mild_failure": "The owner finds you in there.",
            "failure": "You're locked in until teatime.",
            "critical_failure": "The door opens into the same shed, three times over, before it lets you out.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "money_gained": {"critical_success": "+M"},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
        {
            "label": "Hand it in at the hardware shop",
            "conduct": "honest",
            "description": "It's their fault.",
            "critical_success": "The key cutter turns pale, pays you to say nothing and puts it in a jar.",
            "success": "He hangs it on a hook behind the till. It stays.",
            "mild_success": "He says he'll keep it till Friday.",
            "mild_failure": "It's back on the mat before you are.",
            "failure": "He cuts you a second one by mistake.",
            "critical_failure": "He denies ever selling keys, from behind a wall of them.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Post it a long way away",
            "description": "Let it be somebody else's doormat.",
            "critical_success": "A postcard arrives from a lighthouse, thanking you for the key they'd always wanted.",
            "success": "Gone. You check the mat for a week.",
            "mild_success": "Gone, but your mat looks lonely.",
            "mild_failure": "It comes back marked 'return to sender'.",
            "failure": "It comes back with a charge to pay.",
            "critical_failure": "It comes back with friends.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
    ],
}
