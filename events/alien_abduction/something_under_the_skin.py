# Something Under the Skin
# Follow-up to Lights in the Sky.

EVENT = {
    "id": "alien_implant",
    "sets": {"flags": ["alien_implant"]},
    "conditions": {"flags": ["abducted"]},
    "weight": 2,
    "once": True,
    "title": "Something Under the Skin",
    "description": (
        "Ever since that night with the lights, you've had an itch "
        "behind your ear. Today you finally feel it: a small, hard "
        "lump under the skin. Sometimes it beeps.\n\n"
        "Also, your phone keeps picking up a radio station that "
        "doesn't exist."
    ),
    "options": [
        {
            "label": "See a doctor",
            "description": "Get it checked out properly.",
            "success": "The doctor removes it. It dissolves into silver dust in the dish.",
            "failure": "The X-ray machine explodes. The bill does not.",
            "checks": {"money": 1},
            "effects": {"health": "+M", "stress": "-S", "money": "-XS"}
        },
        {
            "label": "Leave it alone",
            "description": "Maybe it's doing something useful.",
            "success": "You can suddenly do complex maths in your head. Thanks, aliens!",
            "failure": "You start speaking in a language nobody recognises. Including you.",
            "checks": {"happiness": 1, "intelligence": 1},
            "effects": {"intelligence": "+L", "stress": "+S"}
        },
        {
            "label": "Sell it online",
            "description": "Someone will pay a fortune for this.",
            "success": "A collector pays a ridiculous amount. No questions asked.",
            "failure": "Your buyer turns out to be a government agent with a lot of questions.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+L", "stress": "+S"}
        },
        {
            "label": "Wrap your head in tin foil",
            "description": "Block the signal.",
            "success": "The beeping stops. You've never felt so free.",
            "failure": "The signal gets louder. Also, people are staring.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "social": "-XS"}
        }
    ]
}
