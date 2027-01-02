# Stuck at the Top

EVENT = {
    "id": "fair_big_wheel",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Stuck at the Top",
    "description": (
        "The big wheel has stopped with your seat right at the top. A voice far below says "
        "it's nothing to worry about and then asks if anyone has a spanner."
    ),
    "options": [
        {
            "label": "Enjoy the view",
            "description": "You may never get this again.",
            "critical_success": "You see the whole town, work out where everything went wrong in your life and fix it on the way down.",
            "success": "A rare, quiet half hour above it all. You come down a calmer person.",
            "mild_success": "Nice view, cold knees.",
            "mild_failure": "The view is mostly the back of the portable toilets.",
            "failure": "A goose lands beside you and stays. It wants the outside seat.",
            "critical_failure": "It rains sideways for two hours and you're the highest thing to rain on.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"stress": "-L", "happiness": "+S"},
            "failure_effects": {"stress": 20},
            "failure_sets": {"flags": ["mood_soggy"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_geese_on_pitch_four",
                                "option": "shoo_them",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "success": "A rare, quiet half hour above it all, with not one goose come to mention pitch four.",
                    "failure": "A goose lands beside you. It has clearly heard about pitch four, and it wants the outside seat.",
                },
            ],
        },
        {
            "label": "Sing to keep spirits up",
            "description": "Loudly, for everyone's benefit.",
            "critical_success": "The whole wheel joins in. Someone films it, and the town is humming it for weeks.",
            "success": "The seats below take up the chorus. It helps enormously.",
            "mild_success": "One other person joins in, a bar behind.",
            "mild_failure": "Someone below shouts that they'd rather be left in silence.",
            "failure": "The wheel restarts only to get you down faster.",
            "critical_failure": "The operator's microphone picks you up and plays you across the whole fair.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"flags": ["mood_viral"]},
        },
        {
            "label": "Climb down",
            "description": "It's just a big ladder, really.",
            "critical_success": "You climb down like a sailor to wild applause and the fair gives you a lifetime of free rides to never do it again.",
            "success": "You reach the ground with oily hands and a new reputation.",
            "mild_success": "You get two spokes down, think better of it and are rescued halfway.",
            "mild_failure": "You climb out, climb back in and pretend you were stretching.",
            "failure": "You slip and hang by your coat until a ladder arrives.",
            "critical_failure": "You let go to wave at someone.",
            "deadly": "Waved from halfway down the big wheel. It was a very good wave.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": -25},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "dare_crane_climb",
                                "option": "climb_to_the_very_top",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "After that business with the cone and the crane, a big wheel is as easy as a small ladder. You're down in no time.",
                    "failure": "You slip and hang by your coat. To think you've been up a crane.",
                },
            ],
        },
    ],
}
