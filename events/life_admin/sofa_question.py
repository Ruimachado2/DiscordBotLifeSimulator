# A rough patch.

EVENT = {
    "id": "life_sofa_question",
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {
        "partner": [
            "dating",
            "married",
        ],
    },
    "weight": 0.5,
    "title": "Who Gets the Sofa?",
    "description": "An argument about the washing up has got bigger. {partner} has just asked, very quietly, who would get the sofa.",
    "options": [
        {
            "label": "Talk it through all night",
            "description": "Properly.",
            "critical_success": "You end up laughing until dawn, closer than ever.",
            "success": "A real talk. Things are better than before.",
            "mild_success": "You make up, carefully.",
            "mild_failure": "Too much gets said. You part, kindly enough.",
            "failure": "You talk until there is no 'us' left. {partner} moves out.",
            "critical_failure": "By morning it's over, and {partner} takes the sofa.",
            "effects": {
                "happiness": "+L",
                "stress": "-M",
            },
            "failure_effects": {
                "happiness": "-L",
                "stress": "+M",
            },
            "checks": {
                "social": 1,
            },
            "failure_sets": {
                "partner": "single",
            },
        },
        {
            "label": "Do all the washing up",
            "description": "For a week.",
            "critical_success": "{partner} is so moved you're excused drying up for life.",
            "success": "Your kind act works.",
            "mild_success": "You make peace, wearing rubber gloves.",
            "mild_failure": "Too little, too late. It's over.",
            "failure": "It was never about the washing up. {partner} leaves.",
            "critical_failure": "You break {partner}'s favourite mug. That's that.",
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "happiness": "-L",
                "stress": 20,
            },
            "difficulty": "hard",
            "failure_sets": {
                "partner": "single",
            },
            "money_lost": {
                "critical_failure": "-XS",
            },
        },
        {
            "label": "End it",
            "key": "call_it_a_day",
            "description": "Keep the sofa.",
            "critical_success": "You part as friends, and {partner} helps you move the sofa.",
            "success": "A simple break-up, and the sofa is yours.",
            "mild_success": "A polite break-up. You keep the sofa.",
            "mild_failure": "You split. The sofa goes to a cousin.",
            "failure": "A miserable split, and no sofa.",
            "critical_failure": "{partner} takes the sofa, the kettle and the good scissors.",
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "happiness": "-M",
                "stress": "+S",
            },
            "choice_sets": {
                "partner": "single",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
    ],
}
