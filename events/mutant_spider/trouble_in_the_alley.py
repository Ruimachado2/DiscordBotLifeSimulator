# Trouble in the Alley
# Final part of the mutant spider story.

EVENT = {
    "id": "spider_hero",
    "conditions": {"flags": ["spider_powers"]},
    "weight": 2,
    "once": True,
    "title": "Trouble in the Alley",
    "description": (
        "Walking home, your new senses tingle. In a dark alley, two "
        "men have cornered an elderly woman and are grabbing at her "
        "handbag. Nobody else has noticed.\n\n"
        "You could stop this. Nobody would ever know it was you."
    ),
    "options": [
        {
            "label": "Step in",
            "description": "You have the power to help.",
            "success": "The muggers run off terrified. The woman calls you her guardian angel.",
            "failure": "You hold back too much and one of them gets a punch in.",
            "checks": {"health": 1},
            "effects": {"happiness": "+L", "social": "+M", "health": "-S", "stress": "+S"}
        },
        {
            "label": "Call the police",
            "description": "Powers or not, let the professionals handle it.",
            "success": "The police arrive in minutes and catch both muggers.",
            "failure": "By the time the police arrive, the muggers are long gone.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-XS"}
        },
        {
            "label": "Become a masked vigilante",
            "description": "Put on a mask. This is only the beginning.",
            "success": "The local news can't stop talking about the mysterious masked hero!",
            "failure": "You trip over your homemade cape. The muggers laugh as they run.",
            "conditions": {"health": {"min": 50}},
            "checks": {"health": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+M", "stress": "+M", "health": "-M"},
            "failure_effects": {"health": "-XXL", "happiness": "-S"},
            "deadly": "Tripped over their own cape mid-rescue. A hero to the end"
        },
        {
            "label": "Walk away",
            "description": "It's not your problem.",
            "success": "Someone else steps in. You tell yourself it worked out fine.",
            "failure": "You see the woman on the news the next day. The guilt is crushing.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-XS", "happiness": "+XS"}
        }
    ]
}
