# Round the Back

EVENT = {
    "id": "shop_saucer",
    "shop": True,
    "title": "Round the Back",
    "description": "A man in a very long coat has something parked behind the launderette.",
    "options": [
        {
            "label": "Buy a second-hand saucer",
            "description": "It hums. It mostly hums.",
            "critical_success": "He throws in a full tank and furry dice. It purrs like a kitten.",
            "success": "A good, solid saucer at a fair price.",
            "mild_success": "It flies, but leans a little to the left.",
            "mild_failure": "The cup holder is missing.",
            "failure": "It starts on the ninth go. It is yours.",
            "critical_failure": "It takes off without you and comes back an hour later, looking sorry. Yours.",
            "checks": {"intelligence": 1},
            "effects": {"money": -200, "happiness": "+L"},
            "failure_effects": {"stress": "+M"},
            "conditions": {
                "flags": ["-item_saucer"],
                "experiences": ["been_galactic_services", "saucer_pilot"],
            },
            "sets": {"flags": ["item_saucer"]},
            "failure_sets": {"flags": ["item_saucer"]},
        },
        {
            "label": "Kick the landing gear",
            "description": "Look like you know about saucers.",
            "critical_success": "He is so impressed that he tells you a splendid story.",
            "success": "A pleasant chat about engines.",
            "mild_success": "It goes clunk.",
            "mild_failure": "Your toe hurts.",
            "failure": "A panel falls off and you leave quickly.",
            "critical_failure": "The alarm goes off and the whole street comes out to look at you.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-XS", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conditions": {"experiences": ["been_galactic_services", "saucer_pilot"]},
        },
    ],
}
