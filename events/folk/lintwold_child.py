# The Night Light

EVENT = {
    "id": "folk_lintwold_child",
    "conditions": {"flags": ["child_lintwold"], "children": {"min": 1}},
    "weight": 2,
    "title": "The Night Light",
    "description": "Your half-Lintwold child can't stop circling the landing lamp.",
    "options": [
        {
            "label": "Turn it into a game",
            "description": "Lean into it.",
            "critical_success": "You dance round it together and they sleep for twelve hours.",
            "success": "Giggles, then bed.",
            "mild_success": "Bed, eventually.",
            "mild_failure": "The shade gets eaten.",
            "failure": "Every lamp is on.",
            "critical_failure": "The whole street's moths arrive to join in.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Keep things ordinary",
            "description": "Cornflakes and bedtime.",
            "critical_success": "A perfectly ordinary day, which turns out to be their favourite ever.",
            "success": "Calm and cosy.",
            "mild_success": "Mostly ordinary.",
            "mild_failure": "Ordinary, apart from the noise.",
            "failure": "Nobody will go to bed.",
            "critical_failure": "Ordinary lasts four minutes.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
