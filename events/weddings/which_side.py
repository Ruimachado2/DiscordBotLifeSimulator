# Bride's Side or Groom's?

EVENT = {
    "id": "wed_which_side",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Bride's Side or Groom's?",
    "description": "Your job is to show guests to their seats. A very old lady at the door says she is on neither side, and has been coming to weddings here since before there was a door.",
    "options": [
        {
            "label": "Give her the best seat",
            "conduct": "kind",
            "description": "Don't argue.",
            "critical_success": "She pats your hand. For the rest of the day everything you drop lands the right way up.",
            "success": "She settles in happily and tells you which marriages will last. This one will.",
            "mild_success": "She takes the seat and your cushion.",
            "mild_failure": "The seat was the bride's mother's.",
            "failure": "She takes the seat, then the next one, then the whole pew.",
            "critical_failure": "She sits in the groom's place and refuses to move until somebody marries her too.",
            "difficulty": "easy",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_success_effects": {"health": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_which_side",
                                "option": "give_her_the_best_seat",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "'You again,' she says, pleased. She settles in and tells you which marriages will last. This one will.",
                    "mild_failure": "'You again,' she says, and takes the seat that was the bride's mother's.",
                },
            ],
        },
        {
            "label": "Ask for her invitation",
            "description": "Rules are rules.",
            "critical_success": "She shows one from 1887, correctly addressed to you. Everyone is impressed by your thoroughness.",
            "success": "She chuckles, produces a crumpled card and takes her seat.",
            "mild_success": "She rummages for so long that the bride has to wait.",
            "mild_failure": "She empties her handbag onto your shoes.",
            "failure": "She bursts into tears in front of everyone.",
            "critical_failure": "She gives you a look that lasts until teatime, and the flower on your jacket droops.",
            "checks": {"social": 1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"social": "-M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_which_side",
                                "option": "give_her_the_best_seat",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "It's the same old lady, and she looks a little hurt that you've forgotten. She produces a crumpled card all the same.",
                    "failure": "It's the same old lady you seated before. 'After I was so nice,' she says, and bursts into tears in front of everyone.",
                },
            ],
        },
        {
            "label": "Make up a third side",
            "description": "Seat her at the back with a sign.",
            "critical_success": "The third side fills up fast and is by far the most fun. You're invited to run it at all future weddings.",
            "success": "A few people with nowhere else to go join her. It's lovely.",
            "mild_success": "It works, though the sign keeps falling over.",
            "mild_failure": "Both real sides want to move to it.",
            "failure": "The third side starts a chant during the vows.",
            "critical_failure": "The third side heckles so loudly the vicar gives up and the neighbours complain.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
    ],
}
