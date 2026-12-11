# The Big Promotion

EVENT = {
    "id": "work_promotion",
    "stages": ["young_adult", "adult"],
    "conditions": {"income": {"min": 1}},
    "title": "The Big Promotion",
    "description": (
        "Your boss calls you into their office. There's a cake shaped "
        "like a briefcase on the desk. \"We're considering you for a "
        "promotion,\" they say. \"But so is Derek.\"\n\n"
        "Derek is standing right outside the door, glaring at the cake."
    ),
    "options": [
        {
            "label": "Present a brilliant plan",
            "description": "Slides. Charts. A laser pointer.",
            "success": "Your presentation is so good the board gives you a standing ovation and a raise.",
            "failure": "The laser pointer is actually a cat toy. The office cat attacks the projector.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "+M"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"income": "+5"}
        },
        {
            "label": "Out-schmooze Derek",
            "description": "Compliments. Coffee. A golf day.",
            "success": "Everyone loves you. Derek is promoted sideways into a broom cupboard.",
            "failure": "Derek is even better at golf than you. And schmoozing. And cake.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "+S"},
            "failure_effects": {"social": "-S", "happiness": "-S"},
            "sets": {"income": "+4"}
        },
        {
            "label": "Let Derek have it",
            "description": "You don't want the stress anyway.",
            "success": "Derek is so grateful he gives you the briefcase cake. Life is calm and delicious.",
            "failure": "Derek becomes your boss. His first act is banning cake.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"}
        },
        {
            "label": "Threaten to quit",
            "description": "Big risk, big reward.",
            "success": "They panic and double your raise. You're now the most expensive person on your floor.",
            "failure": "They call your bluff. Your desk is cleared before you finish your coffee.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "+M"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"income": "+8"},
            "failure_sets": {"income": 0}
        }
    ]
}
