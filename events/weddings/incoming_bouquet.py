# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_wed_incoming_bouquet [weddings/after_wed_incoming_bouquet.py]: stand_very_still on a loss (in 2 to 8 days)
#   after_wed_incoming_bouquet_well [weddings/after_wed_incoming_bouquet_well.py]: stand_very_still on a win (in 2 to 8 days)
# --- End of story links ---

# Incoming Bouquet

EVENT = {
    "id": "wed_incoming_bouquet",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Incoming Bouquet",
    "description": "The bride has turned her back and thrown the bouquet as hard as a cricket player. It is coming straight at you.",
    "options": [
        {
            "label": "Dive for it",
            "description": "Elbows out.",
            "critical_success": "A full-length, airborne, one-handed catch. You are glowing about it for days.",
            "success": "You snatch it from the air to a great cheer.",
            "mild_success": "You end up with most of the stems and a few petals.",
            "mild_failure": "You collide with an auntie and share the bouquet and the bruises.",
            "failure": "You miss and go sliding across the floor on your front.",
            "critical_failure": "You dive clean through the French windows and owe for the glass.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "fitness": "+S"},
            "failure_effects": {"health": -20},
            "critical_success_sets": {"flags": ["mood_pumped"]},
            "money_lost": {"critical_failure": "-S"},
            "deadly": "Dived for a bouquet and simply never stopped",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "family_cliff_wedding",
                                "option": "dive_for_the_bouquet",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You've done this on a cliff. On flat ground it's no trouble, and the cheer is enormous.",
                    "failure": "You managed it on a cliff, in a gale. On a nice flat floor you miss completely and go sliding on your front.",
                },
            ],
        },
        {
            "label": "Hit it on to someone else",
            "key": "volley_it_onward",
            "description": "Not today.",
            "critical_success": "It loops perfectly into the lap of someone who's been waiting years. Instant romance, all your doing.",
            "success": "A quick, clever tap, and someone else gets to be delighted.",
            "mild_success": "You knock it into the trifle, which counts as not catching it.",
            "mild_failure": "It bounces off the ceiling and comes back to you.",
            "failure": "You punch it into the bride's mother.",
            "critical_failure": "You wallop it into the chandelier, where it catches fire.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Stand very still",
            "description": "It can smell fear.",
            "critical_success": "It lands gently in your arms as though it had chosen you. You feel all warm inside.",
            "success": "It sails past and someone else deals with the fuss.",
            "mild_success": "It just hits your ear on the way past.",
            "mild_failure": "It hits you full in the face. Pollen everywhere.",
            "failure": "It knocks your drink all down you.",
            "critical_failure": "A small child tackles you for it and wins.",
            "difficulty": "easy",
            "effects": {"stress": "-XS"},
            "failure_effects": {"health": "-XS", "happiness": "-S"},
            "critical_success_sets": {"flags": ["mood_in_love"]},
            "text_variants": [
                {
                    "conditions": {
                        "partner": [
                            "married",
                        ],
                    },
                    "success": "It sails past. {partner} breathes out.",
                    "mild_success": "It just hits your ear on the way past. {partner} asks if you were reaching for it.",
                },
            ],
        },
        {
            "label": "Catch it the cliff way",
            "description": "One hand, rolling landing.",
            "critical_success": "A one-handed catch and roll across the dance floor. A seagull would have bowed.",
            "success": "You pluck it from the air without spilling your drink.",
            "mild_success": "You catch it, and land slightly on an auntie.",
            "mild_failure": "There's no wind to push it back to you.",
            "failure": "You roll perfectly into the gift table.",
            "critical_failure": "You roll perfectly out of the marquee and into the pond.",
            "effects": {
                "happiness": "+L",
            },
            "checks": {
                "fitness": 1,
            },
            "failure_effects": {
                "health": "-S",
            },
            "conditions": {
                "happened": [
                    {
                        "event": "family_cliff_wedding",
                        "option": "dive_for_the_bouquet",
                        "outcome": "win",
                    },
                ],
            },
        },
    ],
}
