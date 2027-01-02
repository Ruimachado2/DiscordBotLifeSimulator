# Pib has views on crackers.

EVENT = {
    "id": "demon_christmas_crackers",
    "title": "Pib and the Crackers",
    "description": "Pib has opened every cracker in the house from the wrong end. The jokes, he says, are a disgrace to mischief. He has kept the hats.",
    "season": "festive",
    "weight": 3,
    "conditions": {
        "flags": ["demon_haunting"],
    },
    "options": [
        {
            "label": "Write better jokes together",
            "description": "Keep him busy.",
            "critical_failure": "His joke is so bad the windows crack.",
            "failure": "He laughs at his own for an hour.",
            "mild_failure": "Neither of you gets past the knock knock.",
            "mild_success": "You produce one joke that's so bad it's good.",
            "success": "The jokes are so good he forgets to do any harm.",
            "critical_success": "A cracker company buys the lot. Pib wants no credit, only the hats.",
            "checks": {
                "intelligence": 1,
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Pull one with him",
            "description": "Winner keeps the hat.",
            "critical_failure": "It explodes. So does the pudding.",
            "failure": "He wins and boasts about it until bedtime.",
            "mild_failure": "It tears without a bang. Nobody wins.",
            "mild_success": "You get the small plastic fish.",
            "success": "You win the hat. He sulks sweetly.",
            "critical_success": "A perfect bang. Pib is so happy that the whole house is calm.",
            "checks": {
                "health": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "critical_failure_effects": {"health": -30},
        },
    ],
}
