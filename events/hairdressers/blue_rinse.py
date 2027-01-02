# Tuesday Is Pensioners' Day

EVENT = {
    "id": "hair_blue_rinse",
    "stages": ["senior"],
    "title": "Tuesday Is Pensioners' Day",
    "description": "On Tuesdays the salon does cheap hair styling for the over-sixty-fives. For many years the regular customers have been in charge, like a little government.",
    "options": [
        {
            "label": "Claim the window chair",
            "description": "Nobody else dares to sit there.",
            "critical_success": "You take the chair and keep it, even after two votes to throw you out. They elect you leader.",
            "success": "You take the chair and nobody can find a rule against it.",
            "mild_success": "You get half the chair's privileges: the view, but not the biscuits.",
            "mild_failure": "You're moved to the chair by the toilet door.",
            "failure": "A formal complaint is read out while your hair sets.",
            "critical_failure": "You're banned from the biscuit tin for life, and they expect you to live a long time.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "difficulty": "hard",
        },
        {
            "label": "Try something bold",
            "description": "Electric blue. Why not?",
            "critical_success": "You look like a glorious kingfisher. By next Tuesday the whole parliament has gone blue.",
            "success": "It's vivid, it's daring and it suits you.",
            "mild_success": "It's more of a polite lilac, but you like it.",
            "mild_failure": "It comes out grey, which is where you started.",
            "failure": "It comes out in patches, like an old map.",
            "critical_failure": "You're so blue that a small child asks to make a wish.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "hair_box_dye",
                                "option": "guess_the_timing",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "success": "After what you once did at your own sink, electric blue done by a professional feels very restful.",
                    "failure": "It comes out in patches. You've been here before, over your own bath.",
                },
            ],
        },
        {
            "label": "Just have the usual",
            "description": "A wash and style. A chat.",
            "critical_success": "The usual is perfect, the natter is better, and someone's brought lemon drizzle.",
            "success": "You leave with tidy hair and four tips for sore, cold toes.",
            "mild_success": "Nice enough, though you hear about one hip in great detail.",
            "mild_failure": "The rollers are in so tight that your eyebrows stay surprised.",
            "failure": "You doze off and wake up with someone else's style.",
            "critical_failure": "They forget you're under the dryer and lock up for lunch.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "difficulty": "easy",
        },
    ],
}
