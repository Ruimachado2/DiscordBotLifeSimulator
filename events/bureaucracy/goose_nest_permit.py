# A councillor and a goose lodger.

EVENT = {
    "id": "admin_goose_nest_permit",
    "title": "Planning Permission",
    "description": "The goose has submitted plans for a nest: two storeys, a porch and a pond view. It has addressed them to you, its councillor.",
    "weight": 3,
    "conditions": {
        "flags": ["elected_councillor", "goose_lodger"],
    },
    "options": [
        {
            "label": "Approve it",
            "description": "It's only a nest.",
            "critical_failure": "The nest is on the front page, and so are you.",
            "failure": "The goose adds a third storey without asking.",
            "mild_failure": "Lots of people complain.",
            "mild_success": "A quiet approval.",
            "success": "The goose is delighted and keeps out of your room.",
            "critical_success": "The nest wins a design award. You take the credit.",
            "checks": {
                "social": 1,
            },
            "sets": {
                "rep": {
                    "council": "-1",
                },
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "standing": {"success": {"geese": "+1"}},
        },
        {
            "label": "Turn it down",
            "description": "By the book.",
            "critical_failure": "It appeals, in person, at three in the morning.",
            "failure": "It builds it anyway, on your bed.",
            "mild_failure": "It stares at you over breakfast.",
            "mild_success": "It accepts the ruling, packs, and takes your good pillow with it.",
            "success": "It's so cross that it moves out.",
            "critical_success": "It moves out and leaves a thank you card for your fairness.",
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "sets": {
                "rep": {
                    "council": "+1",
                },
                "flags": ["-goose_lodger"],
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": 25,
            },
            "critical_failure_effects": {"stress": 40},
        },
    ],
}
