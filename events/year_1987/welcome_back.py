# Same Barstool

EVENT = {
    "id": "year_1987_welcome_back",
    "place": "year_1987",
    "weight": 10,
    "conditions": {"flags": ["return_visit"], "days_away": {"max": 2}},
    "title": "Same Barstool",
    "description": "Val slides over a drink and asks where you've been. It's been twenty minutes, to her.",
    "options": [
        {
            "label": "Join the pub quiz",
            "description": "You have an unfair advantage.",
            "critical_success": "You answer everything and are carried round the bar.",
            "success": "A winning round.",
            "mild_success": "Second place.",
            "mild_failure": "Your answer hasn't happened yet.",
            "failure": "You are accused of cheating, fairly.",
            "critical_failure": "You mention a telephone with no wire and clear the room.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Play the jukebox",
            "description": "Big tunes.",
            "critical_success": "The whole pub sings with you.",
            "success": "A fine three minutes.",
            "mild_success": "It skips.",
            "mild_failure": "It eats your coin.",
            "failure": "You choose the one Val hates.",
            "critical_failure": "The jukebox catches its cable on your sleeve and follows you.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
