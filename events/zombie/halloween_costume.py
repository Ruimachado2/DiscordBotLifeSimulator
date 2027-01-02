# A zombie on Halloween.

EVENT = {
    "id": "zombie_halloween",
    "title": "Best Costume",
    "description": "It's Halloween. You've answered the door as you are and a small witch has asked, respectfully, how you did the ear.",
    "season": "spooky",
    "forms": ["zombie"],
    "weight": 3,
    "conditions": {},
    "options": [
        {
            "label": "Enter the costume contest",
            "description": "No preparation needed.",
            "critical_failure": "You're disqualified for leaving a finger on the judge.",
            "failure": "You lose to a child in a bin bag.",
            "mild_failure": "Second place, to a better zombie who's cheating with paint.",
            "mild_success": "A rosette for effort, although you made none.",
            "success": "You win. Nobody suspects a thing.",
            "critical_success": "Best costume three streets running. There's a cup.",
            "difficulty": "easy",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "social": "+M",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Stagger round for sweets",
            "key": "lurch_round_for_sweets",
            "description": "For once you fit in.",
            "critical_failure": "You keep the sweets and lose the arm.",
            "failure": "Someone tries to peel your mask off.",
            "mild_failure": "Mostly raisins.",
            "mild_success": "A decent bag of sweets.",
            "success": "Full bucket, warm welcome at every door.",
            "critical_success": "The children make you their leader. So many sweets.",
            "checks": {
                "health": 1,
            },
            "effects": {
                "happiness": "+M",
                "money": "+XS",
            },
            "failure_effects": {
                "stress": 15,
            },
        },
    ],
}
