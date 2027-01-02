# The Pudding Club

EVENT = {
    "id": "twilight_pudding_club",
    "stages": [
        "senior",
    ],
    "title": "The Pudding Club",
    "description": "You've been invited to join the Pudding Club: nine members, one rule (bring a pudding) and a waiting list that only moves for sad reasons.",
    "options": [
        {
            "label": "Bring a proper trifle",
            "description": "Layers and all.",
            "critical_success": "They vote you president on the spot and give you the ceremonial spoon.",
            "success": "The bowl is scraped clean and you're in.",
            "mild_success": "It slumps a little but tastes right.",
            "mild_failure": "The jelly hasn't set.",
            "failure": "You drop it on the step.",
            "critical_failure": "It makes the whole club very ill that afternoon.",
            "effects": {
                "social": "+L",
                "happiness": "+M",
                "money": "-S",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Bring a shop one in your own dish",
            "description": "Who's to know?",
            "critical_success": "Everyone likes it so much that you win the monthly prize money.",
            "success": "Nobody suspects a thing.",
            "mild_success": "One member raises an eyebrow and says nothing.",
            "mild_failure": "There's a label stuck to the bottom of the dish.",
            "failure": "They have the same one at home and say so.",
            "critical_failure": "You are crossed off the list in ink that can't be rubbed out.",
            "effects": {
                "social": "+M",
                "money": "-XS",
            },
            "failure_effects": {
                "social": "-M",
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "conduct": "shifty",
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Eat two of everything",
            "description": "Make it count.",
            "critical_success": "A heroic performance that they'll speak of for years.",
            "success": "A glorious evening and only one button lost.",
            "mild_success": "You manage one and a half of everything.",
            "mild_failure": "The bread and butter pudding defeats you.",
            "failure": "You spend the night upright in a chair.",
            "critical_failure": "Something in the seventh pudding makes you very, very ill.",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "health": -20,
            },
            "difficulty": "hard",
            "checks": {
                "health": 1,
            },
        },
        {
            "label": "Stay on the waiting list",
            "description": "There's dignity in it.",
            "critical_success": "The list moves for a happy reason, for once: a member runs off to get married and leaves you her best pudding basin.",
            "success": "A member sends you the leftovers to keep you interested.",
            "mild_success": "You move from fourth to third.",
            "mild_failure": "Nothing moves.",
            "failure": "You slip down a place, for reasons nobody will explain.",
            "critical_failure": "You're accidentally marked as one of the sad reasons.",
            "effects": {
                "stress": "-S",
                "happiness": "+XS",
            },
            "difficulty": "easy",
        },
    ],
}
