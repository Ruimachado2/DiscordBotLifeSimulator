# Life on the Lily Pad

EVENT = {
    "id": "frog_lily_pad",
    "forms": ["frog"],
    "title": "Life on the Lily Pad",
    "description": (
        "Another day as a frog. The pond is calm. The sun is warm. A "
        "dragonfly hums past, looking delicious, which is a thought you "
        "never expected to have.\n\n"
        "A duck is eyeing your lily pad. It's a very good lily pad."
    ),
    "options": [
        {
            "label": "Catch the dragonfly",
            "description": "Tongue out. Aim true.",
            "success": "Perfect shot. It's crunchy, and you're horrified by how much you enjoyed it.",
            "failure": "You miss and your tongue sticks to the duck. Neither of you enjoys the next ten minutes.",
            "checks": {"health": 1},
            "effects": {"health": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"}
        },
        {
            "label": "Defend the lily pad",
            "description": "This is your home. Hold your ground.",
            "success": "You puff yourself up to twice your size and croak menacingly. The duck backs off. You are king of the pond.",
            "failure": "The duck sits on you. Not aggressively. It just didn't see you.",
            "checks": {"health": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": "-M"}
        },
        {
            "label": "Sunbathe all day",
            "description": "Frogs don't have jobs. Enjoy it.",
            "success": "The most relaxing day you've had in years. No emails, no rent, just warm stone.",
            "failure": "You fall asleep and dry out a bit. You're slightly crispy at the edges.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": "-S"}
        },
        {
            "label": "Make friends with the other frogs",
            "description": "They might know how to turn back.",
            "success": "The other frogs are mostly former humans. They have a support group on Tuesdays. Someone brings flies.",
            "failure": "The other frogs are just frogs. They stare at you. Ribbit.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S"}
        }
    ]
}
