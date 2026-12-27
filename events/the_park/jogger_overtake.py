# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   park_jogger_lesson [the_park/jogger_lesson.py]: race_him on a big win (in 3 to 9 days)
# --- End of story links ---

# The Smug Jogger

EVENT = {
    "id": "park_jogger_overtake",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Smug Jogger",
    "description": "A jogger in a headband has lapped you three times while you were walking. On the third he said 'keep it up, champ'.",
    "options": [
        {
            "label": "Race him",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "park_outdoor_gym",
                                "option": "do_the_full_circuit",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "All those squeaky machines pay off. You pass him humming the first few notes of the anthem.",
                },
            ],
            "description": "One lap. Everything on the line.",
            "critical_success": "You pass him so fast his headband spins. He asks you to coach him. You say you'll think about it.",
            "success": "You beat him by a nose and pretend you aren't dying.",
            "mild_success": "You keep pace for half a lap, then develop a sudden interest in a tree.",
            "mild_failure": "You get a stitch so bad it has its own stitch.",
            "failure": "He jogs backwards alongside you, chatting.",
            "critical_failure": "You sprint straight into the duck pond. He says 'keep it up, champ' from the bank.",
            "difficulty": "hard",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "sets": {"flags": ["mood_pumped"]},
        },
        {
            "label": "Cut across the grass",
            "description": "Geometry is legal.",
            "critical_success": "You appear ahead of him so many times that he questions everything and takes up knitting.",
            "success": "He's baffled to find you in front. You wave.",
            "mild_success": "You get ahead once before he works it out.",
            "mild_failure": "The grass is bog. You arrive late and brown.",
            "failure": "He sees you and calls you a cheat in front of the dog walkers.",
            "critical_failure": "You trample the keeper's prize marigolds, and the keeper wants them replaced.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Let him have it",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "park_jogger_overtake",
                                "option": "race_him",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "He sees it's you, remembers last time and suddenly has a shoelace to do.",
                },
            ],
            "description": "Some people need this.",
            "critical_success": "He trips over his own smugness and you help him up with enormous grace. It's the best moment of your month.",
            "success": "You stroll on in perfect peace.",
            "mild_success": "You let it go, apart from muttering 'champ' all day.",
            "mild_failure": "He laps you again and winks.",
            "failure": "He stops to give you tips. There are so many tips.",
            "critical_failure": "He signs you up for his running club before you can speak. They meet at dawn.",
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
    ],
}
