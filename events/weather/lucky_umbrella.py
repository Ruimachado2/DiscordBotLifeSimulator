# The Umbrella Stand

EVENT = {
    "id": "wx_borrowed_umbrella",
    "title": "The Umbrella Stand",
    "description": "It's bucketing down and the stand by the café door holds one huge golf umbrella. Yours is at home, being dry.",
    "options": [
        {
            "label": "Borrow it",
            "description": "You'll bring it back.",
            "critical_success": "Its owner sees you return it, is moved by such honesty and buys your lunch for a week.",
            "success": "You stay bone dry and drop it back after.",
            "mild_success": "You get most of the way before it blows inside out.",
            "mild_failure": "The owner shouts after you down the street.",
            "failure": "It lifts you off your feet and into a flower bed.",
            "critical_failure": "The owner is a magistrate, and remembers faces.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
                "health": "-XS",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "standing": {
                "critical_failure": {
                    "council": "-1",
                },
            },
            "conduct": "shifty",
        },
        {
            "label": "Ask who owns it",
            "description": "Out loud, to the room.",
            "critical_success": "It belongs to a lovely retired sailor who gives it to you, with a ten pound note found inside.",
            "success": "The owner walks you home under it.",
            "mild_success": "The owner shares it as far as the corner.",
            "mild_failure": "Three people claim it and argue.",
            "failure": "Nobody owns up, and you stand there dripping.",
            "critical_failure": "The owner thinks you're accusing them of something.",
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "conduct": "honest",
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Run for it",
            "description": "Between the drops.",
            "critical_success": "You're so quick that you arrive almost dry, and win a bet on it.",
            "success": "A brisk dash and only damp.",
            "mild_success": "Soaked to the knees.",
            "mild_failure": "Soaked to the skin.",
            "failure": "You skid the length of the pavement.",
            "critical_failure": "A lorry goes through the only puddle that could reach your ears.",
            "effects": {
                "fitness": "+M",
            },
            "failure_effects": {
                "health": "-M",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Order another tea and wait",
            "description": "It can't last.",
            "critical_success": "The rain stops as your cup arrives, and the café says it's on the house with a slice of cake.",
            "success": "A lovely hour watching other people get wet.",
            "mild_success": "It eases off eventually.",
            "mild_failure": "It rains until closing.",
            "failure": "They close and you're put out in the worst of it.",
            "critical_failure": "You wait, drink five teas and are charged a shocking price for every one.",
            "effects": {
                "stress": "-S",
                "money": "-XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "difficulty": "easy",
        },
    ],
}
