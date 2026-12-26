# A vampire at the gym mirrors.

EVENT = {
    "id": "gym_chads_mirror_flex",
    "title": "Flex-Off at the Mirror",
    "description": "Big Winston wants a flex-off in front of the big mirror. You line up beside him. Only one of you appears in it.",
    "forms": ["vampire"],
    "weight": 3,
    "conditions": {
        "flags": ["item_gym"],
    },
    "options": [
        {
            "label": "Flex anyway",
            "description": "Confidence needs no reflection.",
            "critical_failure": "He thinks you've vanished for good and cries until the fire alarm goes off.",
            "failure": "He assumes you've skipped arm day completely, and is very sad.",
            "mild_failure": "He keeps flexing at the space beside you.",
            "mild_success": "He watches the real you and says it's nice.",
            "success": "'You're so shredded you've disappeared,' he whispers, and hugs you.",
            "critical_success": "The whole gym weeps at the invisible physique. It's the greatest ever not seen.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+M",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Offer to judge instead",
            "description": "Somebody has to hold the towel.",
            "critical_failure": "You award it to the mirror version. There are two hurt Winstons.",
            "failure": "You can't decide, and Bernadette decides for you, painfully.",
            "mild_failure": "A draw. Everyone is gently disappointed.",
            "mild_success": "You declare Winston the winner. He's happy.",
            "success": "Your scores are so kind that they make you the permanent judge.",
            "critical_success": "Winston has your scorecard framed.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
