# A werewolf at a sports day.

EVENT = {
    "id": "wolf_sports_day",
    "title": "The Sports Day",
    "description": "You've been asked to help fill the teams at the village sports day. Someone has just thrown a ball, and every hair on your arms has noticed.",
    "forms": ["werewolf"],
    "weight": 3,
    "conditions": {},
    "options": [
        {
            "label": "Keep your mind on the race",
            "description": "Do not look at the ball.",
            "critical_failure": "You fetch the ball, the referee and the referee's hat.",
            "failure": "Disqualified for fetching.",
            "mild_failure": "You stop halfway for a scratch.",
            "mild_success": "A respectable finish.",
            "success": "You win without once fetching anything.",
            "critical_success": "A village record. They put it down to healthy living.",
            "difficulty": "hard",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+M",
                "fitness": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Just fetch it",
            "description": "Be who you are.",
            "critical_failure": "You bury it under the vicar's marquee and the marquee falls.",
            "failure": "You won't give it back.",
            "mild_failure": "You fetch the wrong ball, a hedgehog.",
            "mild_success": "Disqualified, but very happy.",
            "success": "You fetch so beautifully that they add it as an event.",
            "critical_success": "Gold in the new fetching event, and a sausage.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+L",
                "stress": "-M",
            },
            "failure_effects": {
                "social": "-M",
            },
        },
    ],
}
