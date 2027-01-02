# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   diy_cactus_sofa [diy/cactus_sofa.py]: give_the_cactus_a_chair on high failure (in 2 to 6 days)
# --- End of story links ---

# One Small Shelf

EVENT = {
    "id": "diy_shelf_of_destiny",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "One Small Shelf",
    "description": "All you want is one small shelf for one small cactus. You have a drill, a spirit level and no idea what's behind the plaster.",
    "options": [
        {
            "label": "Drill with confidence",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "diy_neighbour_drill",
                                "option": "offer_to_do_the_hole_yourself",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've had practice on your neighbour's wall. Straight up, first go.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "diy_neighbour_drill",
                                "option": "offer_to_do_the_hole_yourself",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "failure": "You've done this to a wall before. There's water and a plumber.",
                },
            ],
            "description": "Why bother measuring?",
            "critical_success": "A perfect hole, a perfect shelf, and behind the plaster an old envelope of notes.",
            "success": "The shelf goes up straight. The cactus approves.",
            "mild_success": "The shelf's up, on a slight slant.",
            "mild_failure": "You make seven holes and fill six with toothpaste.",
            "failure": "You go through a pipe. There's water and a plumber.",
            "deadly": "Drilled with great confidence into every cable at once",
            "critical_failure": "You drill with enormous confidence into every cable at once. The street goes dark, apart from you, briefly, glowing.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"mild_failure": "-XS", "failure": "-M", "critical_failure": "-L"},
        },
        {
            "label": "Use sticky strips",
            "description": "Modern technology.",
            "critical_success": "They hold so well that the shelf will outlast the building. You're very pleased with yourself for weeks.",
            "success": "It sticks. The cactus sits proudly.",
            "mild_success": "It holds, with a cushion underneath just in case.",
            "mild_failure": "The shelf slides down the wall very slowly all evening.",
            "failure": "It drops at midnight and the pot breaks.",
            "critical_failure": "The strips come off with a sheet of plaster the size of a door.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-M"},
        },
        {
            "label": "Give the cactus a chair",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "diy_cactus_sofa",
                                "option": "get_it_a_tiny_sofa",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The cactus has a tiny sofa already, but accepts the chair as a spare.",
                    "failure": "One tiny sofa, one chair, and still it wants yours.",
                },
            ],
            "description": "A clever new idea.",
            "critical_success": "The cactus flowers for the first time ever. It clearly wanted a chair all along.",
            "success": "The cactus looks very comfortable.",
            "mild_success": "It's fine, though you have one fewer chair.",
            "mild_failure": "You sit on it. The cactus, that is.",
            "failure": "Now the cactus wants the sofa.",
            "critical_failure": "You spend the evening with tweezers.",
            "difficulty": "easy",
            "effects": {"happiness": "+XS", "stress": "-S"},
            "failure_effects": {"health": "-XS"},
        },
        {
            "label": "Ask the man in the apron where to drill",
            "description": "Back to aisle nine.",
            "critical_success": "He comes round, taps the wall twice, finds the pipe, the cable and a roll of old banknotes.",
            "success": "He marks a cross in pencil. It's exactly right.",
            "mild_success": "He sells you the right plug and a lot of wrong ones.",
            "mild_failure": "He talks about plaster until the cactus droops.",
            "failure": "He sells you a second drill.",
            "critical_failure": "He sells you an entire wall.",
            "conditions": {
                "happened": [
                    {
                        "event": "diy_hardware_aisle",
                        "option": "ask_the_man_in_the_apron",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": "-M"},
        },
    ],
}
