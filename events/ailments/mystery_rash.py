# The Rash in the Shape of a Duck

EVENT = {
    "id": "ail_mystery_rash",
    "title": "The Rash in the Shape of a Duck",
    "description": "A rash has appeared on your arm. It itches, it's bright pink and it looks exactly like a duck.",
    "options": [
        {
            "label": "See the pharmacist",
            "description": "Roll up the sleeve.",
            "critical_success": "She has a cream for exactly this, throws in a second tube free and the duck waves goodbye.",
            "success": "The cream works by the morning.",
            "mild_success": "The duck fades to a duckling.",
            "mild_failure": "She calls her colleague over to look, and then another.",
            "failure": "The cream makes it spread into a second duck.",
            "critical_failure": "You're allergic to the cream and swell up like a giant vegetable.",
            "effects": {
                "health": "+S",
                "stress": "-S",
                "money": "-XS",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
        },
        {
            "label": "Charge people to see it",
            "description": "It's very good.",
            "critical_success": "The local paper pays to be the only one to show it before it fades.",
            "success": "You make a tidy sum at a pound a peek.",
            "mild_success": "A few people pay in toffees and one pays properly.",
            "mild_failure": "Everyone says it's more of a kettle.",
            "failure": "You scratch it into a blob in front of the queue and give refunds.",
            "critical_failure": "It gets infected and nobody wants to see that.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -20,
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
                "mild_success": "+XS",
            },
            "money_lost": {
                "failure": "-XS",
            },
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Do not scratch it",
            "description": "At all. Ever.",
            "critical_success": "Your willpower is extraordinary and the duck leaves in shame.",
            "success": "You hold out and it clears in two days.",
            "mild_success": "You only scratch it in your sleep.",
            "mild_failure": "You scratch it with a fork and pretend you haven't.",
            "failure": "You scratch until it's a very sore duck.",
            "critical_failure": "You scratch it on a door frame for so long that you need a dressing.",
            "effects": {
                "health": "+S",
            },
            "failure_effects": {
                "health": -15,
                "stress": "+S",
            },
            "checks": {
                "stress": -1,
            },
        },
        {
            "label": "Cover it in porridge",
            "description": "You read it somewhere.",
            "critical_success": "Soothing, effective and there's enough left for breakfast.",
            "success": "The oats do their gentle work.",
            "mild_success": "It helps until the porridge goes hard.",
            "mild_failure": "You walk round all day with a hard crust on.",
            "failure": "A dog takes an enormous interest in your arm.",
            "critical_failure": "The porridge was boiling.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "health": -15,
            },
            "difficulty": "easy",
        },
    ],
}
