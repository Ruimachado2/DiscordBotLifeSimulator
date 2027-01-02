# Bunting Again

EVENT = {
    "id": "thimbledown_welcome_back",
    "place": "thimbledown",
    "weight": 10,
    "conditions": {"flags": ["return_visit"], "days_away": {"max": 2}},
    "forms": ["miniature"],
    "title": "Bunting Again",
    "description": "The little folk have saved you the big matchbox.",
    "options": [
        {
            "label": "Help on the walls",
            "description": "Needles up.",
            "critical_success": "You see off a wasp single handed.",
            "success": "A useful day's work.",
            "mild_success": "You hold a pin.",
            "mild_failure": "You drop the thimble.",
            "failure": "You are chased round the well.",
            "critical_failure": "You knock over the water butt, which is an egg cup.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Tell your tales",
            "description": "Gather round.",
            "critical_success": "They put your story in a very small book.",
            "success": "A happy audience.",
            "mild_success": "A few nod off.",
            "mild_failure": "They've heard it.",
            "failure": "A cricket shouts rude things.",
            "critical_failure": "The cricket does it better.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
