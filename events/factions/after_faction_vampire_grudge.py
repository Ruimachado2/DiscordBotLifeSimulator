# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   faction_vampire_grudge [factions/vampire_hunters.py]: garlic_everything on a win (in 2 to 8 days)
# --- End of story links ---

# Follows faction_vampire_grudge, when "garlic_everything" went well.

EVENT = {
    "id": "after_faction_vampire_grudge",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "faction_vampire_grudge",
        "option": "garlic_everything",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "A Very Polite Cough",
    "description": "Your **garlic defences** kept the shadow out. There's now a polite cough from beyond your front step. A well-dressed vampire, pinching his nose, wishes to discuss terms from a sensible distance.",
    "options": [
        {
            "label": "Hear him out",
            "description": "From inside. With the door on the chain.",
            "critical_success": "He explains, says sorry for hiding near your house and leaves you an antique coin as a sign of peace.",
            "success": "You agree a truce through the letterbox.",
            "mild_success": "You agree to talk again when you smell less.",
            "mild_failure": "He talks about the 1700s until you can't follow him any more.",
            "failure": "You say 'come in' out of habit and spend the night hiding the best chair.",
            "critical_failure": "You sneeze, the door swings open, and he is so offended that he takes your good scarf.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "standing": {
                "critical_success": {"vampires": "+3"},
                "success": {"vampires": "+2"},
                "mild_success": {"vampires": "+1"},
                "critical_failure": {"vampires": "-1"},
            },
        },
        {
            "label": "Take down some garlic",
            "description": "A gesture of goodwill.",
            "critical_success": "He's so moved that he sends a crate of excellent red drink (just juice, he insists).",
            "success": "He bows deeply, and the grudge is done.",
            "mild_success": "He's grateful, though he asks for one more bulb down.",
            "mild_failure": "He thinks it's a trap.",
            "failure": "A different, less polite friend of his slips in and eats your supper.",
            "critical_failure": "You wake with a stiff neck, two marks and an empty biscuit tin.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": 15},
            "conduct": "kind",
            "standing": {
                "critical_success": {"vampires": "+3"},
                "success": {"vampires": "+2"},
                "mild_success": {"vampires": "+1"},
            },
        },
        {
            "label": "Add more garlic",
            "description": "Never negotiate.",
            "critical_success": "He gives up entirely and posts you a surrender. Your soup has never been better.",
            "success": "He retreats, coughing, and doesn't return this week.",
            "mild_success": "He goes, and so do your visitors.",
            "mild_failure": "Your own eyes won't stop watering.",
            "failure": "The shop bill for garlic is astonishing.",
            "critical_failure": "You slip on a bulb and go down the front step into his arms.",
            "effects": {"health": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"failure": "-S"},
            "standing": {
                "success": {"vampires": "-1"},
                "failure": {"vampires": "-1"},
                "critical_failure": {"vampires": "-1"},
            },
        },
    ],
}
