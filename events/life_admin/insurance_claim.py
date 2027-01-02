# A claim refused on a technicality.

EVENT = {
    "id": "life_insurance_claim",
    "weight": 0.8,
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Clause Nine",
    "description": "Something of yours broke and you claimed on the insurance. They've refused: clause nine says 'accidents of an accidental nature' are not covered.",
    "options": [
        {
            "label": "Read the whole policy",
            "description": "All sixty pages.",
            "critical_success": "They've been wrong for years. They pay you triple.",
            "success": "Clause fifty-two says they have to pay. They pay.",
            "mild_success": "You find a gap in the rules: they pay some of it.",
            "mild_failure": "You find nothing, but learn a lot about volcanoes.",
            "failure": "You fall asleep on page four. The deadline passes.",
            "critical_failure": "You find clause ten, which means you owe them.",
            "effects": {
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": 15,
            },
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "money_lost": {
                "critical_failure": "-S",
            },
            "money_gained": {
                "mild_success": "+S",
                "success": "+L",
                "critical_success": "+XL",
            },
        },
        {
            "label": "Phone them and stay calm",
            "description": "Hold music and all.",
            "critical_success": "They pay in full and send a hamper.",
            "success": "They give in. Full payment.",
            "mild_success": "They pay a small amount, to make you go away.",
            "mild_failure": "You reach a person, who is very sorry and nothing else.",
            "failure": "You're cut off after two hours.",
            "critical_failure": "You lose your calm after three hours, and your insurance gets more expensive.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "checks": {
                "stress": -1,
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "money_gained": {
                "mild_success": "+S",
                "success": "+M",
                "critical_success": "+L",
            },
        },
        {
            "label": "Fix it yourself and let it go",
            "description": "Life is short.",
            "critical_success": "Better than new.",
            "success": "Good as new.",
            "mild_success": "A tidy repair and no more hold music.",
            "mild_failure": "It's usable, if you hold it right.",
            "failure": "It stays broken. You pretend it's art.",
            "critical_failure": "You break it more, and something next to it, which is worth a great deal more.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_lost": {"critical_failure": -180},
            "checks": {
                "intelligence": 1,
            },
            "critical_failure_effects": {"stress": 25},
        },
    ],
}
