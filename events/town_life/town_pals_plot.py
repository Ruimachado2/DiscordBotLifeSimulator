EVENT = {
    "id": "town_pals_plot",
    "title": "Up to Something",
    "description": (
        "{pal_a} and {pal_b} are whispering over a very large map. They ask whether you're busy this afternoon."
    ),
    "conditions": {"town": {"pal": {"min": 1}}},
    "options": [
        {
            "label": "Join in",
            "description": "Whatever it is.",
            "critical_success": "It's a surprise picnic for the whole street and you get the credit.",
            "success": "It's a treasure trail for the children and it goes beautifully.",
            "mild_success": "It's a mildly successful sunflower survey.",
            "mild_failure": "It's moving a bench. It's a heavy bench.",
            "failure": "It's moving a bench without permission, and you're holding the end when the council arrives.",
            "critical_failure": "It was never a plan. The three of you are stuck in a skip until teatime.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S", "social": "+S"},
            "standing": {
                "success": {"neighbours": "+1"},
                "failure": {"neighbours": "-1", "council": "-1"},
            },
        },
        {
            "label": "Make your excuses",
            "description": "Something in the oven.",
            "critical_success": "You have a marvellous quiet afternoon.",
            "success": "You have a quiet afternoon.",
            "mild_success": "You have a mostly quiet afternoon.",
            "mild_failure": "They come round to borrow your oven.",
            "failure": "They're hurt and take their map elsewhere.",
            "critical_failure": "Their plan turns out to involve your shed, and goes ahead regardless.",
            "checks": {},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
