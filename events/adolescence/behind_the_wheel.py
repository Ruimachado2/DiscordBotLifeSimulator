# Behind the Wheel

EVENT = {
    "id": "behind_the_wheel",
    "min_age": 17,
    "max_age": 19,
    "title": "Behind the Wheel",
    "description": (
        "You're finally old enough to learn to drive. Freedom is "
        "within reach: no more begging for lifts or waiting for the "
        "last bus home.\n\n"
        "How do you want to learn?"
    ),
    "options": [
        {
            "label": "Pay for proper lessons",
            "description": "A professional instructor. Not cheap.",
            "success": "You pass your test on the first try!",
            "failure": "You fail the test for rolling through a stop sign.",
            "conditions": {"money": {"min": 15}},
            "checks": {"intelligence": 1, "money": 1},
            "effects": {"happiness": 8, "intelligence": 4, "money": -8}
        },
        {
            "label": "Let a parent teach you",
            "description": "Free, but stressful for everyone.",
            "success": "After a few shouting matches, you get the hang of it.",
            "failure": "You scrape the family car against a pillar. Nobody speaks at dinner.",
            "checks": {"stress": -1, "social": 1},
            "effects": {"happiness": 5, "social": 3, "stress": 4}
        },
        {
            "label": "Teach yourself in a car park",
            "description": "How hard can it be?",
            "success": "You become a surprisingly confident driver.",
            "failure": "You stall forty times and give up for the year.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": 5, "intelligence": 2, "stress": -2}
        },
        {
            "label": "Don't bother",
            "description": "Buses are fine. And cheaper.",
            "success": "You save a small fortune on petrol and insurance.",
            "failure": "Every weekend you're stuck waiting for someone to give you a lift.",
            "checks": {"social": 1},
            "effects": {"money": 5, "stress": -2}
        }
    ]
}
