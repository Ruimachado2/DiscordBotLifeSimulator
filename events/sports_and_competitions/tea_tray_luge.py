# Tea Tray Luge Night

EVENT = {
    "id": "sport_tea_tray_luge",
    "stages": ["teen", "young_adult"],
    "title": "Tea Tray Luge Night",
    "description": (
        "It snowed overnight and somebody has discovered that the town "
        "hall's grand marble staircase is unlocked. There are forty steps, "
        "a sharp turn at the bottom and a suit of armour where you'd want a crash mat.\n\n"
        "Someone hands you a tea tray. It says 'A Present from Bognor' on it. A crowd is filming."
    ),
    "options": [
        {
            "label": "Go head first",
            "description": "Maximum speed. Minimum sense.",
            "critical_success": "You fly down all forty steps, take the turn on two corners of the tray and stop an inch from the armour. The crowd goes wild.",
            "success": "A very fast run. You're the fastest of the night and the video gets sent round every group chat in town.",
            "mild_success": "You make it down, but the tray stops at the bottom and you don't. A soft landing in a coat rack.",
            "mild_failure": "You hit the turn sideways and spin like a coin into the cloakroom. Bruised but famous.",
            "failure": "You meet the suit of armour at speed. The armour wins. You hear bells for a week.",
            "critical_failure": "You hit the armour so hard it falls apart and you end up wearing half of it. The fire brigade have to cut you out of the helmet.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": -30},
            "deadly": "Slid down the town hall stairs on a tea tray into a suit of armour",
            "sets": {"flags": ["mood_pumped"]},
        },
        {
            "label": "Sit down and go sensibly",
            "description": "Feet first, both hands on the tray.",
            "critical_success": "A perfectly smooth run. The council caretaker, watching, gives a slow nod of respect and quietly unlocks the side staircase too.",
            "success": "Down you go, bump bump bump, laughing the whole way. A lovely, silly night.",
            "mild_success": "It's mostly fun, though every single step is felt through the tray. You'll sit carefully tomorrow.",
            "mild_failure": "The tray stops halfway and you have to bump the rest of the way down on your bottom.",
            "failure": "You lose the tray on step three and roll the rest of the way like a dropped suitcase.",
            "critical_failure": "The caretaker arrives just as you crash into Mayor {mayor}'s portrait. Your mum is phoned.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": -15},
            "standing": {
                "critical_failure": {"council": "-1"},
                "critical_success": {"council": "+1"},
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "dare_tea_tray_sledge", "option": "sit_on_the_tray_and_go"}
                        ]
                    },
                    "success": "Snow or marble, a tea tray is a tea tray and you've done this behind the church. Bump, bump, bump, laughing all the way.",
                    "failure": "The hill behind the church was kinder. You lose the tray on step three and roll like a dropped suitcase.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "dare_tea_tray_sledge", "option": "wax_the_tray_first"}
                        ]
                    },
                    "success": "Snow or marble, a tea tray is a tea tray and you've done this behind the church. Bump, bump, bump, laughing all the way.",
                    "failure": "The hill behind the church was kinder. You lose the tray on step three and roll like a dropped suitcase.",
                },
            ],
        },
        {
            "label": "Wax the stairs for everyone",
            "description": "Faster is funnier. Probably.",
            "critical_success": "The stairs become a perfect ice slide. Everyone has the night of their lives and they drink to you, the genius behind it.",
            "success": "Everyone goes faster, everyone screams happily, nobody dies. You're credited with the best night of the winter.",
            "mild_success": "It's quicker, but slightly too quick. Two people end up in the gift shop.",
            "mild_failure": "The wax makes the top step so slippery that you go down it without a tray before anyone else does.",
            "failure": "The stairs become very dangerous. Somebody calls the police. You're the one holding the wax.",
            "critical_failure": "You slip at the top, without a tray, down all forty steps and through the front doors into a snowdrift. The video is everywhere.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": -20, "stress": "+S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Film it for everyone",
            "description": "Someone has to film all the crashes.",
            "critical_success": "Your slow-motion edit of the night gets shown on regional news. You're asked to film the next town's Christmas lights switch-on.",
            "success": "You film the best crashes and the video makes you a minor legend all round town.",
            "mild_success": "Good footage, though your thumb is in half of it.",
            "mild_failure": "You forget to press record for the best crash of the night. Nobody forgives you.",
            "failure": "Somebody's tray hits you mid-shot. You have the best footage of a tray coming straight at your face.",
            "critical_failure": "Your phone falls down the stairs on its own, faster than anyone, and smashes into the armour. New record.",
            "money_lost": {"critical_failure": "-S"},
            "effects": {"social": "+S", "happiness": "+S"},
        },
    ],
}
