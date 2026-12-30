# The Turnip Remembers

EVENT = {
    "id": "flumpania_welcome_back",
    "place": "flumpania",
    "weight": 10,
    "conditions": {"flags": ["return_visit"], "days_away": {"max": 2}},
    "title": "The Turnip Remembers",
    "description": "A small crowd has gathered with a banner that says, roughly, 'You Again'.",
    "options": [
        {
            "label": "Give a speech",
            "description": "Use all three words.",
            "critical_success": "They carry you shoulder high to the best soup.",
            "success": "A warm cheer.",
            "mild_success": "Polite clapping.",
            "mild_failure": "You say the wrong soup.",
            "failure": "The banner falls on you.",
            "critical_failure": "You declare a holiday for goats by mistake.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Slip away to a café",
            "description": "Quietly.",
            "critical_success": "Your old table is reserved, with your name in cabbage.",
            "success": "A peaceful bowl.",
            "mild_success": "The soup is fine.",
            "mild_failure": "The café is shut.",
            "failure": "The goat finds you.",
            "critical_failure": "The goat finds you and brings relatives.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
