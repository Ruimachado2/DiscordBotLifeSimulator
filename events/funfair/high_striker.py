# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fair_strongman_pupil [funfair/strongman_pupil.py]: hit_the_sweet_spot on a big win (in 1 to 3 days)
# --- End of story links ---

# Ring the Bell

EVENT = {
    "id": "fair_high_striker",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Ring the Bell",
    "description": (
        "The strongman game runs from WET LETTUCE at the bottom to ABSOLUTE UNIT at the bell. "
        "A small crowd has gathered and someone has handed you the mallet."
    ),
    "options": [
        {
            "label": "Swing with everything",
            "description": "Aim for the bell.",
            "critical_success": "The bell leaves the pole and is found in the next parish. The crowd carries you to the cake tent.",
            "success": "DING. You are officially an Absolute Unit, and you won't let anyone forget it.",
            "mild_success": "You reach STURDY AUNT, just below the bell. A respectable place.",
            "mild_failure": "DAMP BISCUIT. The man offers you a smaller mallet.",
            "failure": "You miss the pad entirely and dig a small trench.",
            "critical_failure": "The mallet flies straight up, rings the bell and comes back down the same way. You're underneath it, looking pleased.",
            "money_lost": {"critical_failure": "-S"},
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"money": "-XS", "happiness": "+M", "fitness": "+S"},
            "sets": {"flags": ["mood_insufferable"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["item_gym"]},
                    "success": "DING. Big Winston happens to be passing, cries openly and says he'll tell the whole gym.",
                    "mild_failure": "DAMP BISCUIT. Tiny Desmond pats your back and says it's a lovely biscuit.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fair_strongman_stall",
                                "option": "make_a_guest_appearance",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "DING. Somebody compares you with the painting on the LEARN THE WRIST stall, and you come out ahead.",
                    "failure": "You miss the pad entirely. A pupil from the LEARN THE WRIST stall looks away politely.",
                },
            ],
            "deadly": "Flattened by their own mallet",
        },
        {
            "label": "Hit the sweet spot",
            "description": "There's a knack to it.",
            "critical_success": "A tiny tap, a perfect ding. The strongman himself asks to be taught.",
            "success": "You find the knack and ring the bell without breaking sweat.",
            "mild_success": "Nearly. The metal weight just touches the bell without a sound.",
            "mild_failure": "The knack is elsewhere today.",
            "failure": "Your gentle tap moves nothing at all, and the crowd says aww.",
            "critical_failure": "You lecture the crowd on technique, then drop the mallet on your own foot.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Hand the mallet on",
            "description": "Give it to the quietest person there.",
            "critical_success": "A tiny old lady rings the bell clean off and shares her winnings with you for choosing her.",
            "success": "They hit the bell and look at you as though you've changed their life.",
            "mild_success": "They do moderately well and seem pleased.",
            "mild_failure": "They didn't want the mallet and now they're stuck with it.",
            "failure": "They score WET LETTUCE and blame you.",
            "critical_failure": "They drop it on the strongman's toes and point straight at you.",
            "money_gained": {"critical_success": "+S"},
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+S"},
        },
        {
            "label": "Lift like the gym taught you",
            "description": "Knees first. Big Winston was very clear.",
            "critical_success": "The bell rings so long that three Gym Chads arrive, sobbing, to carry you home.",
            "success": "DING, with perfect form. Somewhere Big Winston feels it and is proud.",
            "mild_success": "Lovely form, just short of the bell.",
            "mild_failure": "You're so careful about your knees that you barely touch the pad.",
            "failure": "You drop it with a clang and have to apologise to the mallet, as taught.",
            "critical_failure": "You tweak your back showing off the technique.",
            "checks": {"fitness": 1},
            "effects": {"money": "-XS", "fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
            "conditions": {"flags": ["item_gym"]},
            "critical_failure_effects": {"health": -30, "fitness": -20},
        },
    ],
}
