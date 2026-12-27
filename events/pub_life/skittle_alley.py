# The Skittle Alley Reopens

EVENT = {
    "id": "pub_skittle_alley",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Skittle Alley Reopens",
    "description": "The back room skittle alley has been shut since something happened in it. Tonight it's open again, and you've been given the first ball.",
    "options": [
        {
            "label": "Bowl it hard",
            "description": "Make a noise.",
            "critical_success": "All nine go down, and a tenth nobody set up. A cheer, then a thoughtful silence.",
            "success": "A clean strike. The room roars.",
            "mild_success": "Six down, and a respectable thump.",
            "mild_failure": "The ball comes back before it gets there.",
            "failure": "You follow the ball down the alley on your stomach.",
            "critical_failure": "Your shoulder goes one way and the ball goes through the window.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "social": "+S"},
            "failure_effects": {"health": "-M"},
            "money_lost": {"critical_failure": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_skittle_alley",
                                "option": "set_up_the_pins",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You've stood these pins up and know how they lean. A clean strike.",
                    "failure": "You know these pins well, which makes it worse when you follow the ball down the alley on your stomach.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_badger_feud",
                                "option": "suggest_they_settle_it_at_skittles",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've watched two landlords settle a feud on skittles and learnt from their mistakes. A clean strike.",
                    "failure": "You try the throw you saw the landlord of the Ferret use in the great match, and follow the ball down the alley.",
                },
            ],
        },
        {
            "label": "Roll it gently",
            "description": "Respect the alley.",
            "critical_success": "The ball ambles down and the skittles lie down politely one by one.",
            "success": "A neat seven. Very civil.",
            "mild_success": "Three fall, out of kindness.",
            "mild_failure": "It stops an inch short and will not be moved.",
            "failure": "It rolls into the dark at the far end. You hear it for ages.",
            "critical_failure": "It rolls back with a different, older ball.",
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Set up the pins",
            "description": "Be useful down the far end.",
            "critical_success": "You're quick, fearless and unbruised, and the takings jar is shared with you.",
            "success": "Every pin stood up in record time.",
            "mild_success": "You take one skittle to the shin.",
            "mild_failure": "You're still down there when the next ball arrives.",
            "failure": "You spend the night as the tenth pin.",
            "critical_failure": "You find what happened in here last time, and it follows you home, then loses interest.",
            "checks": {"fitness": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"health": "-S"},
            "money_gained": {"critical_success": "+S"},
            "failure_sets": {"flags": ["mood_paranoid"]},
        },
    ],
}
