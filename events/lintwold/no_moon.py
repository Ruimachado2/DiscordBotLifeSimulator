# A werewolf where time stands still has no full moon.

EVENT = {
    "id": "lintwold_no_moon",
    "title": "No Moon Behind the Coats",
    "description": "You've been checking the sky for days. No moon. Time isn't passing, so there will never be a full one. The wolf doesn't know what to do with itself.",
    "forms": ["werewolf"],
    "place": "lintwold",
    "weight": 3,
    "conditions": {},
    "options": [
        {
            "label": "Enjoy it",
            "description": "A whole evening as yourself.",
            "critical_failure": "You relax so much that a mothball bandit steals your socks and shoes.",
            "failure": "You keep waiting for it anyway and can't settle.",
            "mild_failure": "You miss howling more than you expected.",
            "mild_success": "A quiet night in a coat pocket.",
            "success": "The best sleep you've had since you were bitten.",
            "critical_success": "You wake feeling entirely, blissfully ordinary.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-L",
                "health": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Howl at a button",
            "description": "It's round. It's pale. It'll do.",
            "critical_failure": "It's the Moth Duchess's button. She wants a word.",
            "failure": "The button falls on you.",
            "mild_failure": "It's not the same.",
            "mild_success": "The wolf is politely fooled.",
            "success": "A lovely howl. The socks join in.",
            "critical_success": "Lintwold has never heard anything like it, and applauds.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
    ],
}
