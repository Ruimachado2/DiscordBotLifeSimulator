# The Candyfloss That Kept Going

EVENT = {
    "id": "fair_candyfloss",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Candyfloss That Kept Going",
    "description": (
        "The candyfloss machine will not stop. The woman running it has wound a pink cloud "
        "the size of a small shed onto one stick, and she is holding it out to you."
    ),
    "options": [
        {
            "label": "Eat the whole thing",
            "description": "It's mostly air.",
            "critical_success": "You finish it. The whole fair cheers, and you are so full of sugar that you can hear colours until Tuesday.",
            "success": "You get through it in one heroic sitting and feel like you could run to the coast.",
            "mild_success": "You manage most of it. The rest becomes a hat.",
            "mild_failure": "Halfway through you are glued to yourself at the elbows.",
            "failure": "The sugar goes straight to your teeth and then to your temper.",
            "critical_failure": "You disappear into it for twenty minutes and come out pink all over, even your hair. It does not wash off.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "health": "-S"},
            "sets": {"flags": ["mood_wired"]},
        },
        {
            "label": "Share it about",
            "conduct": "kind",
            "description": "Hand lumps to anyone passing.",
            "critical_success": "Your pink gift brings the whole fair together. Two families end an argument that has lasted twelve years.",
            "success": "Strangers take a tuft each and you make several sticky friends.",
            "mild_success": "People accept it politely and look for somewhere to put it.",
            "mild_failure": "The wind takes half of it into a stranger's hair.",
            "failure": "The geese want their share and then everyone else's.",
            "critical_failure": "A man is allergic to pink, or says he is, and makes a tremendous fuss at you.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "sets": {"rep": {"neighbours": "+1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_alien_queue_demonstration",
                                "option": "rope_in_the_whole_street",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You hold it up and a dozen neighbours form a perfect queue without being asked. They've had practice. Everyone gets a tuft.",
                    "failure": "The neighbours queue for it in the approved manner, and you run out halfway down. There is muttering, in an orderly line.",
                }
            ],
        },
        {
            "label": "Politely decline",
            "description": "Nobody needs that much candyfloss.",
            "critical_success": "She's so struck by your restraint that she gives you a normal one and the secret of the machine, which you must never tell.",
            "success": "She nods with respect. You leave with clean fingers, a rare thing here.",
            "mild_success": "She looks hurt but recovers. The cloud goes to the next person.",
            "mild_failure": "She insists. You carry it round unwillingly for an hour.",
            "failure": "She takes offence and tells the other stalls. The hot dog man won't serve you.",
            "critical_failure": "The cloud breaks free and follows you home on the breeze.",
            "difficulty": "easy",
            "effects": {"stress": "-XS", "health": "+XS"},
        },
    ],
}
