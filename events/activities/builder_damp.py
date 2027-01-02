# Fixing the damp when you choose to.

EVENT = {
    "id": "activity_builder_damp",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "activity": True,
    "conditions": {
        "flags": [
            "home_owner",
            "disaster_damp",
        ],
    },
    "title": "A Builder for the Damp",
    "description": "The damp patch on the wall is growing bigger and bigger.",
    "options": [
        {
            "label": "Get the builder in for the damp",
            "description": "Costly and thorough.",
            "critical_success": "Done, and he throws in a free shelf.",
            "success": "Done, and done well.",
            "mild_success": "Done, with footprints everywhere.",
            "mild_failure": "He needs to come back. It isn't clear when.",
            "failure": "He takes a deposit and leaves a ladder.",
            "critical_failure": "He makes the damp much worse and goes on holiday.",
            "effects": {
                "money": "-L",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "-disaster_damp",
                ],
            },
            "failure_sets": {
                "flags": [
                    "spread_damp",
                ],
            },
        },
        {
            "label": "Tackle the damp yourself",
            "description": "You have a bucket.",
            "critical_success": "So good that the neighbours ask you to do theirs.",
            "success": "A sound repair, all your own work.",
            "mild_success": "Fixed, though not prettily.",
            "mild_failure": "A brave attempt. No change for the better.",
            "failure": "It's now worse, and on your clothes.",
            "critical_failure": "You make a hole so big you could push a sofa through it.",
            "effects": {
                "fitness": "+S",
            },
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
                "intelligence": 1,
            },
            "sets": {
                "flags": [
                    "-disaster_damp",
                ],
            },
            "failure_sets": {
                "flags": [
                    "spread_damp",
                ],
            },
        },
    ],
}
