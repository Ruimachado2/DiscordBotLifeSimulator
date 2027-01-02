# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   sea_marmalade_calls [seaside/marmalade_calls.py]: have_a_heart_to_heart on a win (in 3 to 10 days)
# --- End of story links ---

# A Donkey With Opinions

EVENT = {
    "id": "sea_donkey_opinions",
    "title": "A Donkey With Opinions",
    "description": (
        "The donkeys plod up and down the sand, all but one. Marmalade has stopped in the middle of the beach "
        "and the donkey lady says she does this when she is making up her mind about someone."
    ),
    "options": [
        {
            "label": "Ride her anyway",
            "description": "Up you get.",
            "critical_success": "Marmalade canters for the first time in years and carries you the length of the bay to cheers.",
            "success": "A dignified ride, there and back.",
            "mild_success": "There, but not back. You walk home beside her.",
            "mild_failure": "She sits down with you on board.",
            "failure": "She drops you in a rock pool.",
            "critical_failure": "She sets off with you aboard and no intention of stopping, gallops down the slipway and stops dead at the end. You don't.",
            "deadly": "Rode an opinionated donkey straight off the end of the slipway",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": -15},
            "failure_sets": {"flags": ["mood_soggy"]},
        },
        {
            "label": "Have a heart to heart",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sea_marmalade_calls",
                                "option": "offer_her_a_carrot",
                                "outcome": "loss",
                            },
                        ],
                    },
                    "success": "She forgives you your last offering and leans on you warmly.",
                    "failure": "She sighs heavily. She has not forgotten what you offered her last time.",
                },
            ],
            "description": "Talk quietly into her ear.",
            "critical_success": "You leave with a clear head, a new friend and excellent advice, without a word being said.",
            "success": "She leans on you warmly. Something is understood.",
            "mild_success": "She lets you scratch one ear.",
            "mild_failure": "She looks past you at a man with a carrot.",
            "failure": "She sighs heavily and you feel judged.",
            "critical_failure": "She brays your shortcomings to the whole beach, or that is how it sounds.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Help with the donkeys",
            "conduct": "kind",
            "description": "There's always a bucket.",
            "critical_success": "The donkey lady says you are a natural and presses a generous day's money on you.",
            "success": "An honest afternoon, a few coins and the smell of hay.",
            "mild_success": "You clean out the stables. You are thanked.",
            "mild_failure": "Marmalade eats your sun hat while you work.",
            "failure": "You leave a gate open and spend the day herding.",
            "critical_failure": "All six donkeys get loose in the tea rooms.",
            "effects": {"fitness": "+S", "social": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "travel_gap_year_goat",
                                "option": "hire_the_goat_as_a_guide",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "After that goat, donkeys are a holiday. An honest afternoon and a few coins.",
                    "failure": "You trusted them as you trusted the goat. A gate is left open and you spend the day herding.",
                }
            ],
        },
        {
            "label": "Bring her a proper carrot",
            "description": "You know she likes to be asked.",
            "critical_success": "She takes it, considers you at length and lays her head in your lap. The donkey lady has never seen the like.",
            "success": "She accepts it and gets up, her mind made up in your favour.",
            "mild_success": "She eats it and thinks some more.",
            "mild_failure": "She has stopped liking carrots since then.",
            "failure": "Another donkey gets it first and there is a scene.",
            "critical_failure": "She takes the carrot and your sleeve with it.",
            "conditions": {
                "happened": [
                    {
                        "event": "sea_marmalade_calls",
                        "option": "offer_her_a_carrot",
                        "outcome": "win",
                    },
                ],
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "difficulty": "easy",
        },
    ],
}
