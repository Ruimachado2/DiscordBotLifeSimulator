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
    "description": "A row about the washing up has grown. {partner} has just asked, very quietly, who would get the sofa.",
    "options": [
        {
            "label": "Talk it through all night",
            "description": "Properly.",
            "critical_success": "You end up laughing until dawn, closer than ever.",
            "success": "A real talk. Things are better than before.",
            "mild_success": "You patch it up, gingerly.",
            "mild_failure": "Too much gets said. You part, kindly enough.",
            "failure": "You talk until you've run out of us. {partner} moves out.",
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
            "success": "The gesture lands.",
            "mild_success": "A truce, in rubber gloves.",
            "mild_failure": "Too little, too late. It's over.",
            "failure": "It was never about the washing up. {partner} leaves.",
            "critical_failure": "You break {partner}'s favourite mug. That's that.",
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "happiness": "-L",
                "stress": "+M",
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
            "label": "Call it a day",
            "description": "Keep the sofa.",
            "critical_success": "You part as friends, and {partner} helps you move the sofa.",
            "success": "A clean break, and the sofa is yours.",
            "mild_success": "A civil split. You keep the sofa.",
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
