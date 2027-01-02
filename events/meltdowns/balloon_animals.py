# A friendly clown steps into a meltdown.

EVENT = {
    "id": "meltdown_balloon_animals",
    "title": "Squeak",
    "description": "MELTDOWN. You're halfway through shouting at a gate when {clown} appears beside you, silently inflating a balloon.",
    "meltdown": True,
    "no_tokens": True,
    "weight": 3,
    "conditions": {
        "cast": {
            "clown": {
                "min": 1,
            },
        },
    },
    "options": [
        {
            "label": "Watch the balloons",
            "description": "Squeak, twist, squeak.",
            "critical_failure": "One bursts in your ear and you're off again.",
            "failure": "It's a balloon of you, shouting.",
            "mild_failure": "A dog, a sword, another dog.",
            "mild_success": "Somewhere around the giraffe you calm down.",
            "success": "You're holding a balloon swan and feel wonderful.",
            "critical_success": "A whole zoo of balloon animals. You've never been so at peace.",
            "difficulty": "easy",
            "checks": {
                "happiness": 1,
            },
            "sets": {
                "cast": {
                    "clown": "+1",
                },
            },
            "effects": {
                "stress": "-L",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Pop them all",
            "description": "It's what they're for, today.",
            "critical_failure": "You pop the clown's favourite. The silence is terrible.",
            "failure": "The bangs make it worse.",
            "mild_failure": "Briefly satisfying.",
            "mild_success": "The last bang takes the anger with it.",
            "success": "The clown hands you more, approvingly.",
            "critical_success": "You both pop balloons until you're laughing so much you can't stop.",
            "checks": {
                "health": 1,
            },
            "failure_sets": {
                "cast": {
                    "clown": "-1",
                },
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
