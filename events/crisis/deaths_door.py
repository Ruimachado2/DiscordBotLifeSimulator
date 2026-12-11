# Knocking on Death's Door
# Appears when health is very low. Money buys better care.

EVENT = {
    "id": "deaths_door",
    "conditions": {"health": {"max": 25}},
    "weight": 6,
    "title": "Knocking on Death's Door",
    "description": (
        "You wake up on the kitchen floor with no memory of getting "
        "there. Your legs feel like wet noodles. Your vision has gone "
        "slightly purple. A crow is watching you through the window "
        "and taking notes.\n\n"
        "Your body is filing a formal complaint."
    ),
    "options": [
        {
            "label": "Private clinic",
            "description": "Fluffy robes, real doctors, a terrifying bill.",
            "success": "Top doctors fix you up in a week. The robes were so fluffy you almost didn't want to leave.",
            "failure": "The clinic patches you up, but the doctor spends most of the visit telling you about his yacht.",
            "checks": {"money": 1},
            "difficulty": "easy",
            "effects": {"health": 40, "stress": "-M", "money": "-XL"},
            "failure_effects": {"health": "+XL"}
        },
        {
            "label": "Public hospital",
            "description": "Free, but bring a book. And a sandwich.",
            "success": "After a nine-hour wait, a brilliant nurse sorts you out in four minutes flat.",
            "failure": "You wait so long that the man next to you grows a full beard. You're seen eventually.",
            "checks": {"stress": -1},
            "effects": {"health": "+XXL", "stress": "+M"},
            "failure_effects": {"health": "+M", "stress": "+S"}
        },
        {
            "label": "Grandma's healing soup",
            "description": "It's cured everything since 1952.",
            "success": "One spoonful and colour floods back into your face. Grandma says she knew all along.",
            "failure": "The soup is mostly garlic. You feel slightly better, and nobody will come near you.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"health": "+XL", "happiness": "+S"},
            "failure_effects": {"health": "+S", "happiness": "-XS"}
        },
        {
            "label": "Walk it off",
            "description": "It's probably nothing. Probably.",
            "success": "Somehow, against all medical advice, you walk it off. The crow looks disappointed.",
            "failure": "You do not walk it off. You walk into a lamp post.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"health": "+L"},
            "failure_effects": {"health": "-L"},
            "deadly": "Tried to walk it off. It did not walk off"
        }
    ]
}
