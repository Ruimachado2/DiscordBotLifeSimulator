# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pub_chair_sitting [pub_life/chair_sitting.py]: any option on a win (in 4 to 10 days)
# --- End of story links ---

# The Chair by the Fire

EVENT = {
    "id": "pub_chair_by_the_fire",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Chair by the Fire",
    "description": "You have sat down in the good chair. The talking stops. A very old regular in a mustard-yellow cardigan is standing over you with his drink, waiting.",
    "options": [
        {
            "label": "Hold your ground",
            "description": "A chair is a chair.",
            "critical_success": "After an hour of staring he nods, and declares the chair yours on alternate days. Nobody has ever managed that.",
            "success": "He gives up and takes the stool. You're very pleased with yourself.",
            "mild_success": "You keep half the chair. He takes the other half.",
            "mild_failure": "He sits on you.",
            "failure": "The whole pub turns its back on you for the evening.",
            "critical_failure": "He tips your pint into your lap without breaking eye contact.",
            "checks": {"stress": -1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"social": "-M"},
            "critical_success_sets": {"flags": ["mood_smug"]},
            "critical_failure_sets": {"flags": ["mood_soggy"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_chair_by_the_fire",
                                "option": "give_it_up_with_a_bow",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You bowed to him last time. He is so thrown by the change that he takes the stool.",
                    "failure": "He thought you two had an understanding. The whole pub turns its back on you for the evening.",
                },
            ],
        },
        {
            "label": "Give it up with a bow",
            "description": "Know your place.",
            "critical_success": "He's so charmed that he tells you where he hid a tin of coins in 1975. It's still there.",
            "success": "He agrees, looking very important, and buys you a half pint.",
            "mild_success": "He takes the chair without a word, which is high praise.",
            "mild_failure": "You bow into the fire guard.",
            "failure": "He says you've warmed it wrong.",
            "critical_failure": "You back away into the dartboard, mid-match.",
            "difficulty": "easy",
            "effects": {"social": "+S"},
            "failure_effects": {"health": "-S"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Challenge him at dominoes",
            "description": "Winner sits.",
            "critical_success": "You beat the unbeaten. He shakes your hand and gives you his second-best cardigan.",
            "success": "A close game, and the chair is yours tonight.",
            "mild_success": "A draw. You share it in shifts.",
            "mild_failure": "He wins, slowly, tile by tile.",
            "failure": "He wins five games and you stand all night.",
            "critical_failure": "You're caught with a spare domino up your sleeve.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_chair_by_the_fire",
                                "option": "challenge_him_at_dominoes",
                            },
                        ],
                    },
                    "success": "He has been waiting for another game, and has brought his own dominoes. It's close, and the chair is yours tonight.",
                    "failure": "He has been practising since last time. He wins five games and you stand all night.",
                },
            ],
            "critical_failure_effects": {"social": -25},
        },
    ],
}
