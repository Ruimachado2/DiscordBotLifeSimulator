# A Stranger on Your Shoulder

EVENT = {
    "id": "bus_shoulder_sleeper",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "A Stranger on Your Shoulder",
    "description": "A large man in a cardigan has fallen asleep on your shoulder somewhere near the retail park. He is warm, heavy and dribbling slightly.\n\nYour stop is next.",
    "options": [
        {
            "label": "Ease yourself out",
            "description": "One millimetre at a time.",
            "critical_success": "A flawless escape. He murmurs that you're an angel and slips a lottery ticket into your hand, which wins a little.",
            "success": "You slide free and lay his head on your folded scarf. Beautiful work.",
            "mild_success": "You get off, but he keeps the scarf.",
            "mild_failure": "He grabs your arm and calls you Mother.",
            "failure": "He topples over, wakes and is terribly hurt about it.",
            "critical_failure": "Your sleeve comes away with him. You get off the bus in half a coat.",
            "checks": {
                "fitness": 1,
                "stress": -1,
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "mild_success": "-XS",
                "critical_failure": "-S",
            },
        },
        {
            "label": "Stay until he wakes",
            "description": "He clearly needs it.",
            "critical_success": "He wakes refreshed for the first time in years, turns out to be a pastry chef and feeds you for a week.",
            "success": "He wakes two stops later, thanks you and insists on buying you a tea.",
            "mild_success": "He wakes eventually. Your arm does not.",
            "mild_failure": "You ride to the end of the line and back. He thinks you're the one who nodded off.",
            "failure": "You miss your evening entirely.",
            "critical_failure": "He sleeps until the depot, where you are both locked in overnight.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
                "health": "-S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "bus_shoulder_sleeper",
                                "option": "stay_until_he_wakes",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "It's the man in the cardigan again. He wakes two stops later, says 'you!' and insists on buying you a tea.",
                    "failure": "It's him again, and he's brought a pillow. You miss your evening entirely.",
                },
            ],
        },
        {
            "label": "Cough sharply",
            "description": "Brisk but fair.",
            "critical_success": "He leaps up just in time for his own stop and calls you a lifesaver in front of the whole bus.",
            "success": "He sits up, apologises and lets you out.",
            "mild_success": "He sits up, then leans on you again from the other side.",
            "mild_failure": "Your cough turns into a real one, lasting several stops.",
            "failure": "Three other passengers glare at you for disturbing him.",
            "critical_failure": "He wakes swinging an umbrella and catches you a good one.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "health": -15,
                "social": "-S",
            },
        },
    ],
}
