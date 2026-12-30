# Where Have They Gone?

EVENT = {
    "id": "folk_thimbledown_child",
    "conditions": {"flags": ["child_thimbledown"], "children": {"min": 1}},
    "weight": 2,
    "title": "Where Have They Gone?",
    "description": "Your half-Thimbledown child is somewhere in the house. It's a big house.",
    "options": [
        {
            "label": "Search with a magnifying glass",
            "description": "Lean into it.",
            "critical_success": "Found in minutes, having mapped the whole sofa.",
            "success": "Found in the biscuit tin.",
            "mild_success": "Found eventually.",
            "mild_failure": "Found in your sock.",
            "failure": "Found after you've taken up the floor.",
            "critical_failure": "They were in your hair the whole time, giving directions.",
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
