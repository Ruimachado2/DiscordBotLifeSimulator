# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   park_jogger_lesson [the_park/jogger_lesson.py]: race_him on a big win (in 3 to 9 days)
# --- End of story links ---

# The Smug Jogger

EVENT = {
    "id": "park_jogger_overtake",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Smug Jogger",
    "description": "A jogger in a headband has run past you three times while you were walking. On the third he said 'keep it up, champ'.",
    "options": [
        {
            "label": "Race him",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "park_jogger_lesson",
                                "option": "run_him_ragged",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "He's learned everything you taught him. You still beat him, by a whistle.",
                    "failure": "He overtakes you using your own advice, and shouts it back at you.",
                },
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
            "success": "You only just beat him and pretend you aren't dying.",
            "mild_success": "You keep pace for half a lap, then develop a sudden interest in a tree.",
            "mild_failure": "You get such a bad pain in your side that it has its own pain.",
            "failure": "He jogs backwards alongside you, chatting.",
            "critical_failure": "You sprint straight into the duck pond. He says 'keep it up, champ' from the bank.",
            "difficulty": "hard",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": -15, "stress": 15},
            "sets": {"flags": ["mood_pumped"]},
        },
        {
            "label": "Cut across the grass",
            "description": "Shortcuts are allowed.",
            "critical_success": "You appear ahead of him so many times that he questions everything and takes up knitting.",
            "success": "He's baffled to find you in front. You wave.",
            "mild_success": "You get ahead once before he works it out.",
            "mild_failure": "The grass is a muddy swamp. You arrive late and brown.",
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
            "critical_success": "He trips because he's so pleased with himself, and you help him up very kindly. It's the best moment of your month.",
            "success": "You stroll on in perfect peace.",
            "mild_success": "You let it go, apart from muttering 'champ' all day.",
            "mild_failure": "He laps you again and winks.",
            "failure": "He stops to give you tips. There are so many tips.",
            "critical_failure": "He signs you up for his running club before you can speak. They meet at dawn.",
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
        {
            "label": "Blow the coaching whistle",
            "description": "You still have his.",
            "critical_success": "He stops dead, salutes and runs your errands for the afternoon, calling it part of his training.",
            "success": "He drops into star jumps at once. You stroll past in triumph.",
            "mild_success": "He slows, out of habit.",
            "mild_failure": "Three strangers start doing laps for you.",
            "failure": "A dog answers it instead.",
            "critical_failure": "Every jogger in the park converges on you, wanting instruction.",
            "conditions": {
                "happened": [
                    {"event": "park_jogger_lesson", "option": "run_him_ragged", "outcome": "win"}
                ]
            },
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
