# The fridge would like to help with spare parts.

EVENT = {
    "id": "zombie_fridge_offer",
    "title": "The Fridge Has a Suggestion",
    "description": "Your arm came off again. The fridge hums, coldly. 'I have a shelf,' it says. 'Things stay fresh on it. You, clearly, do not.'",
    "forms": ["zombie"],
    "faction": "appliances",
    "weight": 3,
    "conditions": {},
    "options": [
        {
            "label": "Let it look after the arm",
            "description": "Just until you find the glue.",
            "critical_failure": "It shuts the door and says the arm lives here now.",
            "failure": "It files the arm behind the mustard and forgets where.",
            "mild_failure": "You get the arm back, frozen solid.",
            "mild_success": "It keeps well, though it smells of cheese.",
            "success": "Crisp and fresh. It goes back on beautifully.",
            "critical_success": "The fridge is so pleased to be trusted that it polishes your nails too.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "health": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-M",
            },
        },
        {
            "label": "Refuse, you have your pride",
            "description": "You're not a leftover.",
            "critical_failure": "The fridge tells the other appliances. The toaster laughs.",
            "failure": "It defrosts itself at you, all over the floor.",
            "mild_failure": "It ignores you and just hums.",
            "mild_success": "It accepts this, frostily.",
            "success": "It respects a person who knows how long they'll stay fresh.",
            "critical_success": "It's quietly impressed and saves you the best ice.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
