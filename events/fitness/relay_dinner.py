# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_relay_team [fitness/crawl_womans_relay.py]: swim_the_last_leg on a win (in 3 to 10 days)
# --- End of story links ---

# The Relay Team Dinner

EVENT = {
    "id": "fitness_relay_dinner",
    "title": "The Relay Team Dinner",
    "description": "The front crawl woman has booked a table for the relay team, and you swam, so you're on it. She is wearing her swimming cap. There will be a toast: a short speech before a drink.",
    "after": {
        "event": "fitness_relay_team",
        "option": "swim_the_last_leg",
        "outcome": "win",
        "in_days": [3, 10],
    },
    "once": True,
    "stages": ["teen", "young_adult", "adult", "senior"],
    "options": [
        {
            "label": "Give the toast",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wait_pennywhistle_tea",
                                "option": "go_and_make_a_speech",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've had practice at Pennywhistle's birthday. Short, wet-eyed and well received.",
                    "failure": "You slip into your birthday speech and wish the relay many happy returns. It goes very quiet.",
                }
            ],
            "description": "To the fourth swimmer.",
            "critical_success": "She laughs. Nobody has heard it before, and the waiter brings a free pudding.",
            "success": "Short, wet-eyed and well received.",
            "mild_success": "They drink, eventually.",
            "mild_failure": "You thank the man with his head very high out of the water.",
            "failure": "You call it a race between friends. It goes very quiet.",
            "critical_failure": "You spill the lot into her cap.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask about the training plan",
            "description": "She has one.",
            "critical_success": "She shows you the whole folder. You feel stronger just holding it.",
            "success": "You go home with a sensible plan.",
            "mild_success": "It's mostly about towels.",
            "mild_failure": "The plan starts at five tomorrow.",
            "failure": "She times you eating.",
            "critical_failure": "She makes you demonstrate your stroke across the table.",
            "checks": {"intelligence": 1},
            "effects": {"fitness": "+S", "intelligence": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Just eat the chips",
            "description": "You've earned them.",
            "critical_success": "The best chips ever fried, and she quietly passes you hers.",
            "success": "Excellent chips, no speeches.",
            "mild_success": "Good chips, long stories about goggles.",
            "mild_failure": "She counts your chips.",
            "failure": "They're cold.",
            "critical_failure": "She takes them away for the good of the team.",
            "difficulty": "easy",
            "effects": {"happiness": "+M"},
        },
    ],
}
