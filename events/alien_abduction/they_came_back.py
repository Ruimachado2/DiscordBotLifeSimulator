# They Came Back
# Final part of the alien abduction story.

EVENT = {
    "id": "alien_return",
    "conditions": {"flags": ["alien_implant"]},
    "weight": 2,
    "once": True,
    "title": "They Came Back",
    "description": (
        "3 a.m. Your room fills with white light and the hum is back, "
        "louder than ever. A tall grey figure stands at the end of "
        "your bed and holds out a long, thin hand.\n\n"
        "In your head, a calm voice says: \"Come with us.\""
    ),
    "options": [
        {
            "label": "Go with them",
            "description": "When will you get another chance like this?",
            "success": "You see the Earth from orbit and come home a week later, changed forever.",
            "failure": "They drop you off in the wrong country. With no passport.",
            "checks": {"happiness": 1, "health": 1},
            "effects": {"happiness": "+XL", "intelligence": "+L", "social": "-M"}
        },
        {
            "label": "Fight them off",
            "description": "Grab the nearest lamp.",
            "success": "You land a lucky hit and the visitor flees. They won't be back.",
            "failure": "The lamp passes straight through it. You wake up with a headache.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-S", "health": "-S"},
            "failure_effects": {"health": "-XXL"},
            "deadly": "Challenged a spaceship to a fistfight"
        },
        {
            "label": "Ask them to fix the world",
            "description": "Climate, war, the price of rent...",
            "success": "They agree to help with one problem. Your local bus now runs on time.",
            "failure": "They listen, then shake their heads. Humanity is on its own.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+M", "happiness": "+L"}
        },
        {
            "label": "Hide under the duvet",
            "description": "If you can't see them, they can't see you.",
            "success": "After a long silence, the light fades. You think it's finally over.",
            "failure": "You feel a gentle tap on the duvet. They're very patient.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "social": "-XS"}
        }
    ]
}
