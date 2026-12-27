# Points Failure at Muddle Junction

EVENT = {
    "id": "bus_signal_failure",
    "stages": ["young_adult", "adult"],
    "title": "Points Failure at Muddle Junction",
    "description": "Your train has stopped outside Muddle Junction. The guard says the points are frozen, or possibly offended.\n\nWork starts in fifteen minutes and the signal is one bar.",
    "conditions": {
        "flags": ["has_job"],
    },
    "options": [
        {
            "label": "Ring in and tell the truth",
            "description": "Honesty, with sound effects.",
            "critical_success": "Your boss is stuck on the same train, two carriages down. You spend the morning together, getting on famously.",
            "success": "Your boss believes you and tells you to take your time.",
            "mild_success": "Your boss believes about half of it.",
            "mild_failure": "The line cuts out at 'I won't be', which your boss takes badly.",
            "failure": "Your boss says Muddle Junction was closed in 1965. You have no answer.",
            "critical_failure": "You're on speaker in a meeting when you describe what you think of the meeting.",
            "checks": {
                "social": 1,
            },
            "conditions": {
                "flags": ["has_job"],
            },
            "effects": {
                "stress": "-S",
                "social": "+S",
            },
            "performance_lost": {
                "mild_failure": "-XS",
                "failure": "-S",
                "critical_failure": "-L",
            },
        },
        {
            "label": "Work from your seat",
            "description": "Balance it on your knees.",
            "critical_success": "You get a week's work done. Nobody has ever been so productive next to a man with a ferret.",
            "success": "You get plenty done and arrive looking like a hero.",
            "mild_success": "You do some of it, and the ferret does the rest.",
            "mild_failure": "You send the right file to the wrong person.",
            "failure": "Your battery dies with everything unsaved.",
            "critical_failure": "A sharp jolt tips your flask over everything you've got, electronics first.",
            "checks": {
                "intelligence": 1,
                "stress": -1,
            },
            "effects": {
                "intelligence": "+S",
                "money": "+S",
            },
            "performance_lost": {
                "failure": "-S",
                "critical_failure": "-M",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
        },
        {
            "label": "Give up and nap",
            "description": "Trains are for sleeping.",
            "critical_success": "You wake at your stop, on time, rested, to find the guard has tucked your coat round you.",
            "success": "A splendid nap. You arrive late but radiant.",
            "mild_success": "You nap well and arrive with the seat pattern on your face.",
            "mild_failure": "You wake at the far end of the line.",
            "failure": "You wake at the depot, in the dark, to a mop.",
            "critical_failure": "You snore so powerfully that someone films it and sends it round your workplace.",
            "difficulty": "easy",
            "effects": {
                "stress": "-L",
                "health": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "performance_lost": {
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
    ],
}
