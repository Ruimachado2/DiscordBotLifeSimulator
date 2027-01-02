# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_allot_compost [allotments/after_allot_compost.py]: write_it_a_strong_letter on a win (in 2 to 8 days)
#   after_allot_compost_badly [allotments/after_allot_compost_badly.py]: write_it_a_strong_letter on a loss (in 2 to 8 days)
# --- End of story links ---

# The Compost Is Warm

EVENT = {
    "id": "allot_compost",
    "stages": ["teen", "adult", "senior"],
    "title": "The Compost Is Very Warm",
    "description": (
        "The big compost heap at the allotments has started steaming, gurgling and, once, hiccuping. "
        "Somebody has to turn it and everybody else has suddenly gone home."
    ),
    "options": [
        {
            "label": "Turn it with great energy",
            "key": "turn_it_with_gusto",
            "description": "Fork in, breathe through your mouth.",
            "critical_success": "You uncover soil so rich that growers come from three towns to look, and buy a bag.",
            "success": "The heap settles with a grateful burp. You have earned your tea.",
            "mild_success": "Half turned. It seems content with that for now.",
            "mild_failure": "You go in up to the knee and the knee stays fragrant all day.",
            "failure": "The heap burps on you. The bus driver will not let you on.",
            "critical_failure": "You fall in whole. The heap hiccups once, closes over your head and settles down to do what heaps do. Next year's rhubarb is magnificent.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"social": "-S", "health": "-XS"},
            "failure_sets": {"flags": ["mood_smells_of_fish"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "food_courgette_glut",
                                "option": "hide_them_and_say_nothing",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Down in the heap are courgettes you have met before. They made superb soil.",
                    "mild_success": "Half turned. Something courgette-shaped looks up at you, and you stop there.",
                }
            ],
            "deadly": "Swallowed whole by a warm pile of rotting garden waste",
        },
        {
            "label": "Cook a potato in it",
            "description": "It's free heat.",
            "critical_success": "The most perfect jacket potato of your life. You tell no one and think of it for ever.",
            "success": "Soft and fluffy inside, tasting only a little of cut grass.",
            "mild_success": "Cooked on one side. You eat that side.",
            "mild_failure": "You cannot find the potato. It is part of the heap now.",
            "failure": "You find the potato. You should not have eaten it.",
            "critical_failure": "The potato comes out larger than it went in, and you leave in a hurry.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Write it a strong letter",
            "description": "Pinned to the lid. From a safe distance.",
            "critical_success": "The heap calms at once. The council asks to borrow your wording for the drains.",
            "success": "The gurgling stops. Nobody can say why that worked.",
            "mild_success": "It gurgles more quietly.",
            "mild_failure": "The letter rots before anyone reads it.",
            "failure": "The heap hiccups the letter back at you.",
            "critical_failure": "The heap appears to reply. It is not a polite reply, and it is on your shoes.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "standing": {"critical_success": {"council": "+1"}},
        },
        {
            "label": "Ask the slugs to turn it",
            "description": "Old friends from the snail war.",
            "critical_success": "Ten thousand slugs turn it overnight into soil so fine that growers queue to buy it.",
            "success": "By morning it's turned, settled and faintly silver.",
            "mild_success": "They turn the near side and have a rest.",
            "mild_failure": "They'll be with you by the end of the month.",
            "failure": "They eat the fork handle and call it a fee.",
            "critical_failure": "The slugs move in and declare the heap a republic.",
            "conditions": {
                "happened": [
                    {
                        "event": "allot_slug_treaty",
                        "option": "march_out_beside_them",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
