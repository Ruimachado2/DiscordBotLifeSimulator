# The Time Capsule

EVENT = {
    "id": "twilight_time_capsule",
    "stages": [
        "senior",
    ],
    "title": "The Time Capsule",
    "description": "The library is burying a box for people to open in a hundred years. Residents of 'mature experience' are invited to contribute one item and a few wise words.",
    "options": [
        {
            "label": "Put in a recipe",
            "description": "The real one, with the secret.",
            "critical_success": "The librarian tastes a test batch and declares it a treasure of the town.",
            "success": "It goes in, sealed and laminated, and you feel pleasantly immortal.",
            "mild_success": "It goes in, though you leave one ingredient out to be safe.",
            "mild_failure": "You can't remember whether it's one spoon or one cup.",
            "failure": "You burn the test batch and the library smells of it for days.",
            "critical_failure": "The secret turns out to be on the back of the packet, and someone points this out.",
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Write a warning about geese",
            "description": "They should know.",
            "critical_success": "A passing goose reads it over your shoulder, nods gravely and leaves you a coin.",
            "success": "It's judged the most useful thing in the box.",
            "mild_success": "They accept a shortened version.",
            "mild_failure": "The pen runs out at the most important bit.",
            "failure": "A goose takes the letter, and your sandwich with it.",
            "critical_failure": "The geese learn every word you wrote and they are not flattered.",
            "effects": {
                "stress": "-S",
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "standing": {
                "failure": {
                    "geese": "-1",
                },
                "critical_failure": {
                    "geese": "-2",
                },
            },
            "checks": {
                "intelligence": 1,
            },
            "critical_failure_effects": {"stress": 35},
        },
        {
            "label": "Give a speech at the burial",
            "description": "Keep it under an hour.",
            "critical_success": "Not a dry eye. A plaque is promised with your name on it.",
            "success": "Warm applause, and several people ask for a copy.",
            "mild_success": "It goes well up to the part about drains.",
            "mild_failure": "The box is buried while you're still talking.",
            "failure": "You lose your place and read the back of a bus ticket.",
            "critical_failure": "You fall in the hole. The box is fine.",
            "effects": {
                "social": "+L",
            },
            "failure_effects": {
                "social": "-S",
                "health": "-XS",
            },
            "standing": {
                "critical_success": {
                    "council": "+1",
                },
            },
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
            "critical_failure_effects": {"health": -35},
        },
        {
            "label": "Slip in a biscuit",
            "description": "For science.",
            "critical_success": "The librarian finds it so funny that she slips you a fiver from the biscuit jar.",
            "success": "Nobody notices, and you walk home grinning.",
            "mild_success": "It goes in, minus one bite.",
            "mild_failure": "You're caught and made to wrap it properly.",
            "failure": "You're told off in a whisper, which is the worst kind.",
            "critical_failure": "You drop the whole packet into the hole.",
            "effects": {
                "happiness": "+S",
                "stress": "-S",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "difficulty": "easy",
        },
    ],
}
