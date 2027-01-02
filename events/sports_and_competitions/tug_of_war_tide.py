# Tug of War Against the Sea

EVENT = {
    "id": "sport_tug_of_war_tide",
    "title": "Tug of War Against the Sea",
    "description": (
        "Every year the seaside town of Grimsmouth holds its strangest "
        "tradition: a tug of war against the sea. One end of a rope is in "
        "the town's hands. The other end disappears into the waves.\n\n"
        "The sea has never lost. The sea has, in fact, kept the rope for most of the last century."
    ),
    "options": [
        {
            "label": "Anchor the rope",
            "description": "The back of the line. The big job.",
            "critical_success": "With one huge pull you drag the rope out and a startled octopus with it. The town wins for the first time in 112 years.",
            "success": "You hold on tight. It's declared a draw for the first time anyone remembers. Free chips for life.",
            "mild_success": "You hold on for ages before the sea wins, but Mayor {mayor} says you were 'very brave about it'.",
            "mild_failure": "A big wave and you're pulled ankle-deep into the sea. The rope burns are impressive.",
            "failure": "The sea gives one tug and you go in up to your neck. You're fished out by a lifeboat crew who have seen this many times.",
            "critical_failure": "You've tied the rope round your middle, to be safe. The sea gives one great pull and takes you out past the pier, past the boats and for good. The sea wins again.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "fitness": "+S"},
            "failure_effects": {"health": -25},
            "standing": {"mild_success": {"council": "+1"}},
            "failure_sets": {"flags": ["mood_soggy"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "swim_wave_machine",
                                "option": "stand_at_the_deep_end",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You have ridden the leisure centre's biggest wave and you are not impressed by this one. A draw, for the first time anyone remembers.",
                    "failure": "The sea has clearly heard about you and the wave machine. One tug and you go in up to your neck.",
                },
            ],
            "deadly": "Lost a tug of war to the sea",
        },
        {
            "label": "Pull in the middle",
            "description": "Safety in numbers.",
            "critical_success": "You start a chant so loud and exciting that the sea seems, for a moment, to hesitate. The town calls it the closest year ever.",
            "success": "You pull, you cheer, you lose, you have a wonderful time. That's the tradition.",
            "mild_success": "You lose with the rest, gracefully, with only slightly damp shoes.",
            "mild_failure": "Everyone in the line falls over, one after another, and you end up at the bottom of a heap of wet townsfolk.",
            "failure": "A wave knocks the whole team flat. Your sandwich, left on the sand, is taken by the sea as a prize.",
            "critical_failure": "You're the only one who doesn't let go. You're towed along the beach for a hundred metres in front of everyone.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Negotiate with the sea",
            "description": "Shout at it, politely.",
            "critical_success": "You make a heartfelt speech. The sea goes still, then gently returns three lost rings, a bicycle and the 1974 trophy.",
            "success": "Something in the way you talk to it works. The sea lets go of the rope. The town gives you a sash.",
            "mild_success": "The sea doesn't let go, but it does seem calmer. A nice wave splashes your feet. Friendly, maybe.",
            "mild_failure": "People stare. A seagull steals your notes.",
            "failure": "The sea answers with a big wave right in your face. The town agrees that's a no.",
            "critical_failure": "You offend the sea. It's been rough at Grimsmouth ever since, and everyone knows whose fault it is.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fitness_new_year_dip",
                                "option": "swim_out_to_the_buoy_with_them",
                            }
                        ]
                    },
                    "success": "The sea remembers you from the winter mornings with the Grey Bobbles. It lets go of the rope. The town gives you a sash.",
                    "mild_success": "The sea recognises you and is gentle with you, apart from your shoes.",
                    "failure": "The sea says hello to an old swimming friend the only way it knows. A big wave, right in the face.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "fitness_new_year_dip", "option": "dip_in_up_to_your_knees"}
                        ]
                    },
                    "success": "The sea remembers you from the winter mornings with the Grey Bobbles. It lets go of the rope. The town gives you a sash.",
                    "mild_success": "The sea recognises you and is gentle with you, apart from your shoes.",
                    "failure": "The sea says hello to an old swimming friend the only way it knows. A big wave, right in the face.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fitness_new_year_dip",
                                "option": "carry_the_forever_warm_pebble_into_the_water",
                            }
                        ]
                    },
                    "success": "The sea remembers you from the winter mornings with the Grey Bobbles. It lets go of the rope. The town gives you a sash.",
                    "mild_success": "The sea recognises you and is gentle with you, apart from your shoes.",
                    "failure": "The sea says hello to an old swimming friend the only way it knows. A big wave, right in the face.",
                },
            ],
        },
        {
            "label": "Sit on the pier with an ice cream",
            "description": "Watch the town lose. Again.",
            "critical_success": "A lovely afternoon, an ice cream with two chocolate flakes, and a dolphin leaps right in front of you. A perfect day.",
            "success": "Sun, sea, ice cream and the pleasure of watching other people get wet.",
            "mild_success": "Nice, though a seagull watches your ice cream the whole time, very closely.",
            "mild_failure": "The seagull wins. It takes the whole cone and the flake.",
            "failure": "A big wave hits the pier and soaks you and your ice cream through.",
            "critical_failure": "The rope snaps, whips up and knocks your ice cream into your face from forty metres away. Very strange.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "money_lost": {"success": "-XS", "critical_success": "-XS"},
        },
    ],
}
