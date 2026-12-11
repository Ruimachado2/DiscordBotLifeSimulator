# Behind the Wheel

EVENT = {
    "id": "behind_the_wheel",
    "stages": ["teen", "young_adult"],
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
            "difficulty": "easy",
            "effects": {"happiness": "+M", "intelligence": "+S", "money": "-S"}
        },
        {
            "label": "Let a parent teach you",
            "description": "Free, but stressful for everyone.",
            "success": "After a few shouting matches, you get the hang of it.",
            "failure": "You scrape the family car against a pillar. Nobody speaks at dinner.",
            "checks": {"stress": -1, "social": 1},
            "effects": {"happiness": "+S", "social": "+XS", "stress": "+S"}
        },
        {
            "label": "Teach yourself in a car park",
            "description": "How hard can it be?",
            "success": "You become a surprisingly confident driver.",
            "failure": "You stall forty times and give up for the year.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": "+S", "intelligence": "+XS", "stress": "-XS"}
        },
        {
            "label": "Don't bother",
            "description": "Buses are fine. And cheaper.",
            "success": "You save a small fortune on petrol and insurance.",
            "failure": "Every weekend you're stuck waiting for someone to give you a lift.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"money": "+XS", "stress": "-XS"}
        }
    ]
}
