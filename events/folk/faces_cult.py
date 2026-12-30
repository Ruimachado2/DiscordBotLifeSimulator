# Sister Fennel

EVENT = {
    "id": "folk_faces_cult",
    "weight": 0.6,
    "faction": "cult",
    "title": "Sister Fennel",
    "description": "Sister Fennel of the Lesser Llama is rattling a tin and remembers your name, naturally.",
    "options": [
        {
            "label": "Stop for a chat",
            "description": "Sociable.",
            "critical_success": "She gives you a humble biscuit of astonishing quality.",
            "success": "A gentle chat.",
            "mild_success": "A leaflet.",
            "mild_failure": "Two leaflets.",
            "failure": "You're put on a mailing list.",
            "critical_failure": "You're still there at dusk, holding the tin.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask what the tin is for",
            "description": "Useful.",
            "critical_success": "The roof fund. She shows you the plans, and they're charming.",
            "success": "Fair enough.",
            "mild_success": "Something about hay.",
            "mild_failure": "She answers in a hum.",
            "failure": "You're asked to carry it.",
            "critical_failure": "The bottom falls out and you're both on your knees in the road.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
