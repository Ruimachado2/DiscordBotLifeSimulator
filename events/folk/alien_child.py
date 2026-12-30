# Parents' Evening, Orbit

EVENT = {
    "id": "folk_alien_child",
    "conditions": {"flags": ["child_alien"], "children": {"min": 1}},
    "weight": 2,
    "title": "Parents' Evening, Orbit",
    "description": "Your half-alien child wants help with a school project about gravity.",
    "options": [
        {
            "label": "Switch it off for science",
            "description": "Lean into it.",
            "critical_success": "The kitchen floats and your child gets top marks.",
            "success": "A brilliant little model.",
            "mild_success": "It hovers a bit.",
            "mild_failure": "A neighbour's cat goes up.",
            "failure": "You're all on the ceiling till teatime.",
            "critical_failure": "Gravity comes back all at once, with the soup.",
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
