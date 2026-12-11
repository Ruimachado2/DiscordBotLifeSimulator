# Lights in the Sky
# The start of the alien abduction story. Rare, and happens only once.

EVENT = {
    "id": "alien_abduction",
    "sets": {"flags": ["abducted"]},
    "weight": 0.3,
    "once": True,
    "title": "Lights in the Sky",
    "description": (
        "You're walking home late on an empty country road when every "
        "streetlight goes out at once. A low hum fills the air. Above "
        "you, a ring of silent lights hangs in the sky.\n\n"
        "A beam of white light hits the road ten metres ahead, and "
        "it's moving towards you."
    ),
    "options": [
        {
            "label": "Run for it",
            "description": "Into the trees, as fast as you can.",
            "success": "You dive into the woods and the beam sweeps past. You don't sleep for days.",
            "failure": "The light catches you mid-stride. Everything goes white. You wake up in a field, three hours later.",
            "checks": {"health": 1},
            "difficulty": "easy",
            "effects": {"health": "+XS", "stress": "+M"}
        },
        {
            "label": "Try to communicate",
            "description": "Raise your hands and hum a friendly tune.",
            "success": "The lights hum back. You wake up in your bed knowing things you shouldn't.",
            "failure": "Whatever they say, it isn't friendly. Your ears ring for a week.",
            "checks": {"intelligence": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+L", "happiness": "+M", "stress": "+S"}
        },
        {
            "label": "Film everything",
            "description": "Nobody will believe you without proof.",
            "success": "Your shaky video goes viral. You're on the evening news!",
            "failure": "The footage is just a blurry white blob. People think you faked it.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S", "stress": "+S"}
        },
        {
            "label": "Pretend it isn't happening",
            "description": "Close your eyes and keep walking.",
            "success": "When you open your eyes, the lights are gone. Was it a dream?",
            "failure": "You open your eyes on a metal table, surrounded by grey faces.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+XS"}
        }
    ]
}
