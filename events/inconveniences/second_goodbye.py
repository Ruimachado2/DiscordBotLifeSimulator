# You're both going the same way.

EVENT = {
    "id": "small_second_goodbye",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "weight": 1.5,
    "title": "Goodbye Again",
    "description": "You've done a long, warm goodbye, with a hug. Then you both set off in the same direction.",
    "options": [
        {
            "label": "Walk together in silence",
            "description": "Nothing left to say.",
            "critical_failure": "Four miles. Not one word. They live next door to where you're going.",
            "failure": "You both try to talk at once, for a mile.",
            "mild_failure": "You discuss the pavement.",
            "mild_success": "A bearable walk.",
            "success": "A comfortable silence, as it turns out.",
            "critical_success": "You have the best chat of your life, and they pay for chips.",
            "effects": {
                "stress": "+XS",
                "happiness": "+S",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Suddenly need a shop",
            "description": "Any shop.",
            "critical_failure": "It's a wedding dress shop. They follow you in to help.",
            "failure": "They need the same shop.",
            "mild_failure": "You buy batteries you don't need.",
            "mild_success": "A short wait by the crisps and they've gone.",
            "success": "A clean escape.",
            "critical_success": "You buy a scratch card to look busy and it wins.",
            "effects": {
                "stress": "-S",
            },
            "money_lost": {
                "mild_failure": "-XS",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Run",
            "description": "No explanation.",
            "critical_failure": "You run into a lamp post in full view. They help you up and you walk together.",
            "failure": "They think it's a race, and win.",
            "mild_failure": "You get a stitch at the corner. They stroll past.",
            "mild_success": "You make it round the corner, puffing.",
            "success": "Vanished. A mystery for them to enjoy.",
            "critical_success": "You run so well a club asks you to join.",
            "effects": {
                "fitness": "+S",
                "happiness": "+XS",
            },
            "checks": {
                "fitness": 1,
            },
            "failure_effects": {
                "health": "-XS",
                "social": "-S",
            },
        },
    ],
}
