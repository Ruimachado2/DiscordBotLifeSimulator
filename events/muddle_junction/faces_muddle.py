# Stationmaster Quince

EVENT = {
    "id": "folk_faces_muddle",
    "weight": 0.6,
    "place": "muddle_junction",
    "title": "Stationmaster Quince",
    "description": "Stationmaster Quince salutes and offers you the only chair at Muddle Junction.",
    "options": [
        {
            "label": "Salute back",
            "description": "Sociable.",
            "critical_success": "You're awarded the Order of the Platform.",
            "success": "A quick, neat greeting.",
            "mild_success": "A wobbly salute.",
            "mild_failure": "Wrong hand.",
            "failure": "You knock their cap off.",
            "critical_failure": "You start a serious quarrel with platform two.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Help with the announcements",
            "description": "Useful.",
            "critical_success": "The speaker says your name, and means it.",
            "success": "A clear message.",
            "mild_success": "Mostly audible.",
            "mild_failure": "Feedback.",
            "failure": "You announce your lunch.",
            "critical_failure": "You say the word nobody says.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 15},
        },
    ],
}
