# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_sea_penny_falls [seaside/after_sea_penny_falls.py]: feed_it_your_change on a win (in 2 to 8 days)
#   after_sea_penny_falls_badly [seaside/after_sea_penny_falls_badly.py]: feed_it_your_change on a loss (in 2 to 8 days)
# --- End of story links ---

# The Penny Falls

EVENT = {
    "id": "sea_penny_falls",
    "title": "The Penny Falls",
    "description": (
        "In the arcade at the end of the pier, a great heap of coins hangs over the edge of the machine, "
        "with a plush octopus perched on top. It has been about to fall since before you were born."
    ),
    "options": [
        {
            "label": "Feed it your change",
            "description": "One more will do it.",
            "critical_success": "The whole shelf goes. Coins, octopus and a standing ovation from the change booth.",
            "success": "A lovely clatter. You come out ahead.",
            "mild_success": "You win back most of what you put in and feel like a genius.",
            "mild_failure": "The coins move a hair and stop, smugly.",
            "failure": "Your change is gone and the heap has not stirred.",
            "critical_failure": "You keep going until your pockets are inside out and the octopus winks.",
            "effects": {"happiness": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": "-M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "travel_leftover_coins",
                                "option": "keep_them_for_next_time",
                                "outcome": "win",
                            }
                        ]
                    },
                    "failure": "Your change and a few foreign coins from the jar go in. The heap does not care for either.",
                }
            ],
        },
        {
            "label": "Give the machine a nudge",
            "description": "With the hip. Casually.",
            "critical_success": "A nudge of pure artistry. The octopus drops into your arms and nobody saw.",
            "success": "A small shower of coins and an innocent face.",
            "mild_success": "A few coins fall, and the alarm very nearly goes off.",
            "mild_failure": "You bruise your hip on a very solid machine.",
            "failure": "The alarm goes. The arcade man puts your picture on the wall.",
            "critical_failure": "The glass cracks and everyone on the pier turns to look.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L"},
            "money_gained": {"success": "+S", "critical_success": "+M"},
            "money_lost": {"critical_failure": -160},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Watch someone else lose",
            "description": "Free entertainment.",
            "critical_success": "The man before you gives up, you find his forgotten coin and it brings the lot down.",
            "success": "A relaxing hour of watching other people hope.",
            "mild_success": "You watch, and really want to have a go.",
            "mild_failure": "Somebody else wins the octopus in one go.",
            "failure": "You are accused of putting people off.",
            "critical_failure": "A child beats you to the last seat and then beats you at everything.",
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
