# A henchperson looks after a zombie.

EVENT = {
    "id": "hench_carries_bits",
    "title": "Carrying the Bits",
    "description": "{hench} has been following you with a carrier bag. There's an ear in it, two fingers and something they'd rather not discuss.",
    "forms": ["zombie"],
    "weight": 3,
    "conditions": {
        "flags": ["has_henchperson"],
    },
    "options": [
        {
            "label": "Put yourself back together",
            "description": "With their help.",
            "critical_failure": "Your ear goes on your knee and stays there.",
            "failure": "The glue was the wrong glue.",
            "mild_failure": "Two fingers swapped. You'll manage.",
            "mild_success": "Everything is back, more or less.",
            "success": "Good as new, for someone dead. A lovely job.",
            "critical_success": "You've never been so well assembled. {hench} takes a bow.",
            "checks": {
                "intelligence": 1,
            },
            "critical_success_sets": {
                "flags": ["hench_loyalty_up"],
            },
            "effects": {
                "health": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": "-S",
            },
        },
        {
            "label": "Tell them to keep the bag",
            "description": "You've got spare parts.",
            "critical_failure": "They leave it on a bus.",
            "failure": "A dog finds it.",
            "mild_failure": "They look hurt and a bit green.",
            "mild_success": "They accept the honour.",
            "success": "They treasure it, in a tasteful box.",
            "critical_success": "Nobody has ever trusted them with so much. They'd follow you anywhere.",
            "checks": {
                "social": 1,
            },
            "sets": {
                "flags": ["hench_loyalty_up"],
            },
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
