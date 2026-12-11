# Waking Up Different
# Follow-up to A Strange Little Spider.

EVENT = {
    "id": "spider_powers",
    "sets": {"flags": ["spider_powers"]},
    "conditions": {"flags": ["spider_bitten"]},
    "weight": 2,
    "once": True,
    "title": "Waking Up Different",
    "description": (
        "You wake up stuck to the ceiling. Literally. You can sense "
        "your phone ringing before it makes a sound, and you just "
        "bent a metal spoon by accident while stirring your tea.\n\n"
        "That spider was definitely not normal."
    ),
    "options": [
        {
            "label": "Test your limits",
            "description": "Rooftops, walls, how far can you jump?",
            "success": "You leap between buildings like it's nothing. This is the best day ever!",
            "failure": "You misjudge a jump and land in a skip full of rubbish.",
            "checks": {"health": 1, "happiness": 1},
            "effects": {"health": "+M", "happiness": "+L", "stress": "+S"}
        },
        {
            "label": "Keep it a secret",
            "description": "Act normal. Nobody can know.",
            "success": "You keep your powers under control and nobody suspects a thing.",
            "failure": "You accidentally rip a door off its hinges in front of your neighbour.",
            "checks": {"stress": -1, "intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "intelligence": "+S"}
        },
        {
            "label": "Tell your best friend",
            "description": "You can't carry this alone.",
            "success": "Your friend is amazed and swears to keep your secret forever.",
            "failure": "Your friend thinks you're having a breakdown and calls your parents.",
            "conditions": {"social": {"min": 30}},
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M", "stress": "-S"}
        },
        {
            "label": "Win money at arm wrestling",
            "description": "There's a bar downtown with a cash prize.",
            "success": "You beat the champion without breaking a sweat and walk out with the prize.",
            "failure": "You win too easily. Someone accuses you of cheating and a fight breaks out.",
            "checks": {"health": 1, "social": 1},
            "effects": {"money": "+M", "social": "+S", "stress": "+XS"}
        }
    ]
}
