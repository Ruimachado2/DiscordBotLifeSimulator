# School Photos

EVENT = {
    "id": "folk_vampire_child",
    "conditions": {"flags": ["child_vampire"], "children": {"min": 1}},
    "weight": 2,
    "title": "School Photos",
    "description": "Your half-vampire child's school photo has come back showing an empty chair.",
    "options": [
        {
            "label": "Paint them in",
            "description": "Lean into it.",
            "critical_success": "A portrait so good the school hangs it in the hall.",
            "success": "A charming likeness.",
            "mild_success": "It's roughly a child.",
            "mild_failure": "It looks like a parsnip.",
            "failure": "The paint runs.",
            "critical_failure": "The head teacher frames the parsnip in reception.",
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
