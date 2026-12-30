# A wasp landlord in the loft.

EVENT = {
    "id": "house_wasps",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "flags": [
            "home_owner",
        ],
    },
    "title": "The Loft Has New Management",
    "description": "There are wasps in your loft. They've put up a notice. From the first of the month, you owe them rent.",
    "options": [
        {
            "label": "Call pest control",
            "description": "Men in white suits.",
            "critical_success": "Gone, and they've left a jar of something sweet by way of deposit.",
            "success": "Gone in an hour.",
            "mild_success": "Gone, after a long standoff on the ladder.",
            "mild_failure": "He gets half of them. The other half raise the rent.",
            "failure": "The wasps don't let him in.",
            "critical_failure": "The pest man reads the notice, says it's legally sound and charges you for the advice.",
            "effects": {
                "money": "-M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Pay the rent",
            "description": "Anything for a quiet life.",
            "critical_success": "They like you so much they guard the house and refund the lot.",
            "success": "Model landlords. They leave the loft cleaner than before.",
            "mild_success": "A fair arrangement. They leave when it gets cold.",
            "mild_failure": "They take it and hum at night anyway.",
            "failure": "They take the money and keep the whole upstairs.",
            "critical_failure": "They put it up the next day, and again at lunch.",
            "effects": {
                "money": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
        {
            "label": "Take the matter up there yourself",
            "description": "With a broom.",
            "critical_success": "They surrender and sign the notice over to you.",
            "success": "A brilliant campaign. The loft is yours.",
            "mild_success": "They move out, to your shed.",
            "mild_failure": "You win the hatch and lose the loft.",
            "failure": "You retreat down the ladder at speed, without touching it.",
            "critical_failure": "You're stung in places you can't show a doctor.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
        },
    ],
}
