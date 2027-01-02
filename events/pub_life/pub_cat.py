# The Pub Cat Has Chosen

EVENT = {
    "id": "pub_pub_cat",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Pub Cat Has Chosen",
    "description": "The Ferret's cat, who weighs about as much as a small barrel, has gone to sleep on your lap. It is your round.",
    "options": [
        {
            "label": "Never move again",
            "description": "Those are the rules.",
            "critical_success": "The cat purrs for five hours and you have never known such peace. Others bring you drinks.",
            "success": "A warm, quiet, blissful evening.",
            "mild_success": "Lovely, though you lose all feeling in one leg.",
            "mild_failure": "You miss your bus, your tea and your round, and people remember the round.",
            "failure": "The cat turns round and digs in every claw.",
            "critical_failure": "You're there until Sunday. Your legs will never forgive you.",
            "difficulty": "easy",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Stand up holding the cat",
            "description": "Take it with you.",
            "critical_success": "The cat allows it, a first. You're spoken of as a chosen one.",
            "success": "You get the drinks in with a cat over one shoulder.",
            "mild_success": "You make it halfway before being told to sit.",
            "mild_failure": "The cat pours itself back onto the chair.",
            "failure": "The cat swipes the tray out of your hand.",
            "critical_failure": "The cat launches off your face. You buy the round twice.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"social": "+M", "fitness": "+S"},
            "failure_effects": {"health": -15, "social": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Bribe it with pork scratchings",
            "description": "Everyone has a price.",
            "critical_success": "The cat takes one, bows, and comes back with a coin from under the old wooden bench.",
            "success": "It accepts the fee and relocates to a stranger.",
            "mild_success": "It takes the scratchings and only half moves.",
            "mild_failure": "It takes the scratchings and stays.",
            "failure": "Now three cats want scratchings.",
            "critical_failure": "The pub cat is on a diet, and the landlord is livid.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"social": "-S"},
            "money_gained": {"critical_success": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_pub_cat",
                                "option": "never_move_again",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "It has not forgotten your lap. It takes the fee, with visible regret, and moves to a stranger.",
                    "mild_failure": "It remembers your lap. It takes the scratchings and stays.",
                },
            ],
        },
    ],
}
