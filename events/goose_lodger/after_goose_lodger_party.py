# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   goose_lodger_party [goose_lodger/party.py]: go_out_until_it_s_over on a win (in 2 to 8 days)
# --- End of story links ---

# Follows goose_lodger_party, when "go_out_until_it_s_over" went well.

EVENT = {
    "id": "after_goose_lodger_party",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "conditions": {
        "flags": ["goose_lodger"],
    },
    "after": {
        "event": "goose_lodger_party",
        "option": "go_out_until_it_s_over",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "A Return Invitation",
    "description": "You left forty geese to their party and didn't spoil a single honk. A stiff card has now arrived: **you're invited to theirs**. Dress: smart. Bring: bread.",
    "options": [
        {
            "label": "Bake something splendid",
            "description": "Arrive with a proper loaf",
            "critical_success": "Your loaf is passed round in silence, then everyone honks very loudly. You're given the good cushion.",
            "success": "Good bread. You are welcome all night.",
            "mild_success": "A bit dense, but they appreciate the effort.",
            "mild_failure": "It hasn't risen. They're polite, in a chilly way.",
            "failure": "You drop it in a puddle on the way.",
            "critical_failure": "It's so hard that it chips a beak. You're asked to leave.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Dance all night",
            "description": "You've heard what goose dancing is like",
            "critical_success": "You lead the conga. Geese will talk of it for years.",
            "success": "You keep up with the best of them and then sleep very deeply.",
            "mild_success": "You manage two dances and sit down.",
            "mild_failure": "You tread on somebody's foot. It's a big foot.",
            "failure": "You mistake a solemn ceremony for a dance and join in.",
            "critical_failure": "Your knees give out in the middle of a dance move and you're carried home on a tray.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "standing": {"critical_success": {"geese": "+1"}, "failure": {"geese": "-1"}},
        },
        {
            "label": "Send your apologies",
            "description": "Forty was enough the first time",
            "critical_success": "Your note is so warm that they send a plate of the best bits round.",
            "success": "They accept it. You have a blissfully quiet night.",
            "mild_success": "Accepted, though someone honks under your window at midnight.",
            "mild_failure": "They send a goose to check you're really ill.",
            "failure": "You're seen at the chip shop.",
            "critical_failure": "The party moves to your house, since you can't come to it.",
            "effects": {"stress": "-S", "health": "+S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"failure": {"geese": "-1"}, "critical_failure": {"geese": "-1"}},
        },
    ],
}
