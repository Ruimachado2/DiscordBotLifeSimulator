# A master baker offers Grizelda a cake.

EVENT = {
    "id": "altar_cake_offering",
    "title": "A Cake for Grizelda",
    "description": "You're passing the altar with a cake tin. The statue's eyes have followed the tin the whole way.",
    "faction": None,
    "weight": 2,
    "conditions": {
        "experiences": ["master_baker"],
    },
    "options": [
        {
            "label": "Offer the whole cake",
            "description": "Your best one.",
            "critical_failure": "It's lemon. She has a long-standing grudge against lemon.",
            "failure": "It sinks in the middle as you set it down.",
            "mild_failure": "She picks at it.",
            "mild_success": "The plate comes back empty.",
            "success": "Not a crumb left, and the statue looks almost pleased.",
            "critical_success": "She asks for the recipe. Nobody has ever seen her smile before.",
            "checks": {
                "intelligence": 1,
            },
            "sets": {
                "rep": {
                    "goddess": "+2",
                },
            },
            "failure_sets": {
                "rep": {
                    "goddess": "-1",
                },
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Eat it in front of her",
            "description": "Slowly.",
            "critical_failure": "She will remember this for a thousand years.",
            "failure": "Your next bite turns to gravel.",
            "mild_failure": "A crumb goes down the wrong way.",
            "mild_success": "Delicious, and you feel watched.",
            "success": "You enjoy every bite and get away with it.",
            "critical_success": "It's so good that even your gloating is forgiven.",
            "checks": {
                "happiness": 1,
            },
            "sets": {
                "rep": {
                    "goddess": "-1",
                },
            },
            "failure_sets": {
                "rep": {
                    "goddess": "-2",
                },
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+M",
            },
        },
    ],
}
