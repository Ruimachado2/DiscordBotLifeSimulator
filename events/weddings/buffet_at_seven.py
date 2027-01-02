# The Buffet Opens at Seven

EVENT = {
    "id": "wed_buffet_at_seven",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Buffet Opens at Seven",
    "description": "It is six fifty-eight. The cling film is still on. Around you, eighty wedding guests are pretending not to edge towards the table.",
    "options": [
        {
            "label": "Strike first",
            "description": "Be first to the food.",
            "critical_success": "You leave with every last prawn and nobody sees a thing. You are unbearably pleased.",
            "success": "A magnificent plateful, secured with dignity.",
            "mild_success": "You get the sausage rolls but lose the good sandwiches.",
            "mild_failure": "You're caught with your hand under the cling film.",
            "failure": "Your towering plate collapses down the front of you.",
            "critical_failure_effects": {"health": -15},
            "critical_failure": "You trip and take the whole trestle table with you. There is a charge for the china.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "critical_success_sets": {"flags": ["mood_smug"]},
            "money_lost": {"critical_failure": -110},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "demon_haunting",
                        ],
                    },
                    "success": "Pib holds a second plate under the table. A magnificent haul, secured with almost no dignity.",
                    "failure": "Pib tugs your elbow and the towering plate goes down your front.",
                },
            ],
        },
        {
            "label": "Help the caterers",
            "conduct": "kind",
            "description": "Unwrap, refill, carry.",
            "critical_success": "The caterers send you home with a tray of everything and a few coins from the tip jar.",
            "success": "You're a natural. The couple are very grateful.",
            "mild_success": "You help a bit and get first go at the trifle.",
            "mild_failure": "You spend the evening refilling a bowl of crisps that empties instantly.",
            "failure": "You carry the quiche upside down.",
            "critical_failure": "You serve the decorative fruit, which was wax.",
            "checks": {"social": 1, "health": 1},
            "effects": {"social": "+M"},
            "money_gained": {"critical_success": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_behind_the_bar",
                                "option": "pull_pints",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "After an hour behind the bar at the Ferret, a buffet is nothing. The couple are very grateful.",
                    "mild_success": "You serve like you're still pulling pints, and get first go at the trifle.",
                },
            ],
        },
        {
            "label": "Wait your turn",
            "description": "Someone has to.",
            "critical_success": "Your manners are so fine that the cook brings you a secret hot plate.",
            "success": "There's plenty left, and it's lovely.",
            "mild_success": "You get some egg sandwiches and the end of a quiche.",
            "mild_failure": "Only the bits of parsley are left.",
            "failure": "You queue for forty minutes for what turns out to be the cloakroom.",
            "critical_failure": "You faint from hunger into the gift table.",
            "difficulty": "easy",
            "effects": {"health": "+S"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_buffet_at_seven",
                                "option": "strike_first",
                                "outcome": "critical_failure",
                            },
                        ],
                    },
                    "success": "Having met a trestle table before, you keep well back. There's plenty left, and it's lovely.",
                    "mild_failure": "You keep so far back from the tables that only the bits of parsley are left.",
                },
            ],
        },
    ],
}
