# One Toothbrush Too Many

EVENT = {
    "id": "rel_move_in_together",
    "stages": ["young_adult", "adult"],
    "conditions": {
        "partner": "dating",
        "living": ["parents", "shared"],
    },
    "weight": 3,
    "title": "One Toothbrush Too Many",
    "description": "{partner} has left a toothbrush, two jumpers and a small cactus at your home. 'We could get our own place,' they say.",
    "options": [
        {
            "label": "Find a flat together",
            "description": "Pack up and move.",
            "critical_success": "The first flat you see is perfect and cheap, and the cactus loves the window.",
            "success": "You get the keys and picnic on the bare floor.",
            "mild_success": "You get a small flat that smells of soup, and it's yours.",
            "mild_failure": "Somebody else signs first.",
            "failure": "The deposit goes on the wrong flat and you're back where you started.",
            "critical_failure": "The flat falls through, and you each blame the cactus.",
            "effects": {
                "happiness": "+L",
                "stress": "+S",
                "money": "-M",
            },
            "sets": {
                "living": "own_place",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Ask them to marry you instead",
            "description": "Skip a step.",
            "critical_success": "They say yes among the jumpers. The wedding is small and perfect, cactus included.",
            "success": "They say yes, and you're married within the season.",
            "mild_success": "They say yes, so long as the cactus is at the wedding. It is. You're married.",
            "mild_failure": "They say, 'One thing at a time.'",
            "failure": "They say they only asked about a flat.",
            "critical_failure": "They take the toothbrush and go home to think.",
            "sets": {
                "partner": "married",
            },
            "effects": {
                "happiness": "+XL",
            },
            "difficulty": "hard",
            "checks": {
                "happiness": 1,
            },
            "failure_effects": {
                "stress": 20,
            },
        },
        {
            "label": "Clear them a drawer",
            "description": "A careful step.",
            "critical_success": "They're thrilled and fill it with chocolate for you.",
            "success": "You're both happy with that.",
            "mild_success": "The drawer is too small.",
            "mild_failure": "They take up three.",
            "failure": "The drawer sticks.",
            "critical_failure": "They open the wrong drawer and find your old love letters.",
            "effects": {
                "happiness": "+S",
                "stress": "-S",
            },
            "difficulty": "easy",
        },
        {
            "label": "Return the cactus",
            "description": "Gently.",
            "critical_success": "They laugh and say you're right, it's too soon, and bring a smaller one.",
            "success": "They understand.",
            "mild_success": "They sulk briefly.",
            "mild_failure": "They're hurt.",
            "failure": "They're very hurt.",
            "critical_failure": "You drop the cactus, and pick spines out of your leg all evening.",
            "effects": {
                "stress": "+XS",
                "intelligence": "+XS",
            },
            "checks": {
                "social": 1,
            },
            "conduct": "honest",
        },
    ],
}
