# Miniature: getting the scientist to make you big again.

EVENT = {
    "id": "miniature_back_to_size",
    "title": "The Unshrinking",
    "forms": ["miniature"],
    "weight": 1,
    "weight_grows": 3,
    "conditions": {"cast": {"scientist": "met"}},
    "description": "{scientist} is crawling across your floor with a magnifying glass, calling your name. They have the ray with them, and this time it is pointing backwards.",
    "options": [
        {
            "label": "Jump up and down",
            "description": "Get noticed before you get trodden on.",
            "critical_success": "They spot you at once. One zap and you're full size again, half an inch taller than before and grinning.",
            "success": "They see you, they zap you, and you're yourself again. Chairs have never felt so good.",
            "mild_success": "You're back to normal, though your left ear takes until supper to catch up.",
            "mild_failure": "They don't see you, and wander into the next room.",
            "failure": "They kneel on you. Gently, but still.",
            "critical_failure": "They sneeze, and you are blown under the wardrobe for the day.",
            "checks": {"fitness": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": "-S"},
            "sets": {"form": "human"},
        },
        {
            "label": "Fix the ray yourself",
            "description": "You're small enough to get inside it.",
            "critical_success": "You rewire it from the inside so beautifully that {scientist} weeps. Out you pop, full size and brilliant.",
            "success": "A twist of one wire and the ray puts you right.",
            "mild_success": "It works on the second go. You smell of toast.",
            "mild_failure": "You can't tell which wire is which.",
            "failure": "A spark throws you across the colander.",
            "critical_failure": "The ray hiccups and you shrink even further for a whole hour, which is very frightening.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-M"},
            "sets": {"form": "human", "cast": {"scientist": "+1"}},
            "critical_failure_effects": {"stress": 25},
        },
        {
            "label": "Stay small a while longer",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["mut_gills"],
                    },
                    "success": "They shrug and fill a teacup for you. You spend the day in your private swimming pool, breathing happily at the bottom.",
                    "mild_success": "You wave them off and doze underwater in a teacup.",
                },
            ],
            "description": "There are perks.",
            "critical_success": "{scientist} understands completely and builds you a doll's-house palace with running water.",
            "success": "They shrug and leave you some crumbs. A very restful day.",
            "mild_success": "You wave them off and have a nap in a teacup.",
            "mild_failure": "You regret it almost at once.",
            "failure": "They leave, and tread on your bed on the way out.",
            "critical_failure": "They go on holiday. A very long, very small week follows.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Send Gerald to fetch {scientist}",
            "description": "A hamster is very hard to overlook.",
            "critical_failure": "Gerald fetches a sock instead and looks pleased. {scientist} goes home.",
            "failure": "Gerald gets distracted by a sunflower seed for the whole visit.",
            "mild_failure": "{scientist} admires Gerald at length and doesn't take the hint.",
            "mild_success": "After some tugging at a trouser leg, they follow him to you. You're full size again.",
            "success": "Gerald marches {scientist} straight to you. One zap and you're yourself.",
            "critical_success": "Gerald arrives steering {scientist} by the shoelaces and operates the ray himself. A perfect job.",
            "conditions": {
                "cast": {
                    "hamster": {
                        "min": 1,
                    },
                },
            },
            "difficulty": "easy",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "form": "human",
                "cast": {
                    "hamster": "+1",
                },
            },
        },
    ],
}
