# National Day

EVENT = {
    "id": "folk_flumpania_child",
    "conditions": {"flags": ["child_flumpania"], "children": {"min": 1}},
    "weight": 2,
    "title": "National Day",
    "description": "Your half-Flumpanian child needs a costume for Flumpanian National Day.",
    "options": [
        {
            "label": "Build a giant turnip",
            "description": "Lean into it.",
            "critical_success": "First prize and a place on a stamp.",
            "success": "A very fine turnip.",
            "mild_success": "A turnip, broadly.",
            "mild_failure": "It looks like an onion, which is treason.",
            "failure": "They get stuck in the door.",
            "critical_failure": "The turnip rolls downhill with them in it, waving.",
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
