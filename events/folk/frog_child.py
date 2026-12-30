# Swimming Gala

EVENT = {
    "id": "folk_frog_child",
    "conditions": {"flags": ["child_frog"], "children": {"min": 1}},
    "weight": 2,
    "title": "Swimming Gala",
    "description": "Your half-frog child has entered the school gala.",
    "options": [
        {
            "label": "Cheer very loudly",
            "description": "Lean into it.",
            "critical_success": "A world record, a medal and a ribbit of triumph.",
            "success": "A clear win.",
            "mild_success": "A good second.",
            "mild_failure": "Disqualified for hopping.",
            "failure": "They eat a fly on the blocks.",
            "critical_failure": "They refuse to leave the water until midnight.",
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
