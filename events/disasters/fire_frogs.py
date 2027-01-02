# Friendly frogs and a fire.

EVENT = {
    "id": "disaster_fire_frogs",
    "title": "The Pond Turns Up",
    "description": "There's a queue of frogs up the garden path, every one of them with its cheeks full.",
    "no_tokens": True,
    "faction": None,
    "weight": 3,
    "conditions": {
        "flags": ["disaster_fire"],
        "rep": {
            "frogs": {
                "min": 4,
            },
        },
    },
    "options": [
        {
            "label": "Let them spit",
            "description": "Stand back.",
            "critical_failure": "They spit on you by mistake, at length.",
            "failure": "Not enough frogs. The fire spreads.",
            "mild_failure": "A lot of damp, some fire.",
            "mild_success": "Volley after volley. It works.",
            "success": "The fire is out and the frogs take a bow.",
            "critical_success": "The finest display ever seen. The pond will sing of it.",
            "difficulty": "easy",
            "checks": {
                "social": 1,
            },
            "sets": {
                "flags": ["-disaster_fire"],
                "rep": {
                    "frogs": "+1",
                },
            },
            "failure_sets": {
                "flags": ["spread_fire"],
            },
            "effects": {
                "happiness": "+L",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Run them a bath to refill",
            "description": "Teamwork.",
            "critical_failure": "They all get in and refuse to get out.",
            "failure": "The bath overflows into the wrong room.",
            "mild_failure": "Slow going.",
            "mild_success": "A steady supply and a dying fire.",
            "success": "The frogs make a very good fire team.",
            "critical_success": "They're so pleased with the bath that they'd do anything for you.",
            "checks": {
                "intelligence": 1,
            },
            "sets": {
                "flags": ["-disaster_fire"],
                "rep": {
                    "frogs": "+1",
                },
            },
            "failure_sets": {
                "flags": ["spread_fire"],
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
