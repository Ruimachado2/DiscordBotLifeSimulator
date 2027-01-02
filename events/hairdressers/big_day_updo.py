# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   hair_pigeon_upstairs [hairdressers/pigeon_upstairs.py]: go_taller on mild failure (next day)
# --- End of story links ---

# The Tall Hairdo

EVENT = {
    "id": "hair_big_day_updo",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Tall Hairdo",
    "description": "For reasons nobody can now remember, you've agreed to a very tall hairstyle. The stylist is on a stepladder.",
    "options": [
        {
            "label": "Go taller",
            "description": "Why stop now?",
            "critical_success": "It brushes the ceiling and stays perfect. You're photographed beside it for the town calendar.",
            "success": "A magnificent tower. Doorways will simply have to manage.",
            "mild_success": "Tall and proud, with a gentle lean to the west.",
            "mild_failure": "A pigeon moves into the upper floors.",
            "failure": "It collapses in the middle and you look like a failed pudding.",
            "critical_failure": "It catches in a ceiling fan, and you go round with it, faster and faster, until you leave by the skylight. The stylist says the hair held beautifully.",
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": -15},
            "difficulty": "hard",
            "money_lost": {"critical_failure": "-S"},
            "sets": {"flags": ["mood_smug"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "hair_beard_of_bees",
                                "option": "volunteer_your_head",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The last of the barber's balm holds it up like a builder's frame. Doorways will simply have to manage.",
                    "failure": "The balm attracts company, and the whole tower sags under the weight of bees.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "hair_pigeon_upstairs",
                                "option": "let_it_stay_until_spring",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "A magnificent tower, built by someone who has had a bird living in their hair and fears nothing.",
                    "failure": "The tower collapses. A familiar-looking pigeon at the window seems very disappointed.",
                },
            ],
            "deadly": "Wore their hair too tall for a ceiling fan",
        },
        {
            "label": "Ask for something modest",
            "description": "A sensible mound.",
            "critical_success": "Elegant, restrained and admired by all. The stylist says you have taste.",
            "success": "A neat little bun. It stays put all day.",
            "mild_success": "Nice, though the stylist keeps adding to it when you look away.",
            "mild_failure": "Modest to the point of invisible.",
            "failure": "The stylist is so bored that they do it with one hand and it shows.",
            "critical_failure": "The stylist takes 'modest' as an insult and builds the tower out of spite.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "difficulty": "easy",
        },
        {
            "label": "Hold it up yourself",
            "description": "Balance is everything.",
            "critical_success": "You move like royalty. People step aside without knowing why.",
            "success": "Upright and careful, you get through the whole day intact.",
            "mild_success": "You manage it, but can only look straight ahead.",
            "mild_failure": "By lunch your neck is stiff and sore.",
            "failure": "You bow to someone by accident and can't get back up.",
            "critical_failure": "The whole thing topples into a trifle.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
