# The Grey Days

EVENT = {
    "id": "depression",
    "conditions": {"happiness": {"max": 20}},
    "weight": 4,
    "title": "The Grey Days",
    "description": (
        "For weeks now, everything has felt heavy. You struggle to "
        "get out of bed, things you used to love feel pointless, "
        "and you've stopped answering messages.\n\n"
        "Something has to change."
    ),
    "options": [
        {
            "label": "See a therapist",
            "description": "Get professional help. It isn't cheap.",
            "success": "Talking to someone helps. Slowly, the fog starts to lift.",
            "failure": "The first sessions are hard and you're not sure it's working yet.",
            "conditions": {"money": {"min": 15}},
            "checks": {"money": 1},
            "effects": {"happiness": "+XL", "stress": "-L", "money": "-S"}
        },
        {
            "label": "Open up to a friend",
            "description": "Let someone close know what you're going through.",
            "success": "Your friend listens without judging. You feel much less alone.",
            "failure": "The conversation is awkward and you feel misunderstood.",
            "conditions": {"social": {"min": 30}},
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+S", "stress": "-S"}
        },
        {
            "label": "Start a daily routine",
            "description": "Walks, regular sleep, small goals.",
            "success": "Small wins add up. You start to feel like yourself again.",
            "failure": "You manage a few days, then the routine falls apart.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"happiness": "+M", "health": "+M", "stress": "-S"}
        },
        {
            "label": "Push through alone",
            "description": "Keep your head down and hope it passes.",
            "success": "It takes time, but the worst of it eventually passes.",
            "failure": "Bottling it up only makes everything feel worse.",
            "checks": {"stress": -1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+S", "social": "-S", "stress": "+S"}
        }
    ]
}
