# The Grey Days

EVENT = {
    "id": "depression",
    "min_age": 16,
    "max_age": 100,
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
            "effects": {"happiness": 15, "stress": -10, "money": -8}
        },
        {
            "label": "Open up to a friend",
            "description": "Let someone close know what you're going through.",
            "success": "Your friend listens without judging. You feel much less alone.",
            "failure": "The conversation is awkward and you feel misunderstood.",
            "conditions": {"social": {"min": 30}},
            "checks": {"social": 1},
            "effects": {"happiness": 12, "social": 5, "stress": -5}
        },
        {
            "label": "Start a daily routine",
            "description": "Walks, regular sleep, small goals.",
            "success": "Small wins add up. You start to feel like yourself again.",
            "failure": "You manage a few days, then the routine falls apart.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"happiness": 8, "health": 6, "stress": -5}
        },
        {
            "label": "Push through alone",
            "description": "Keep your head down and hope it passes.",
            "success": "It takes time, but the worst of it eventually passes.",
            "failure": "Bottling it up only makes everything feel worse.",
            "checks": {"stress": -1, "health": 1},
            "effects": {"happiness": 5, "social": -5, "stress": 5}
        }
    ]
}
