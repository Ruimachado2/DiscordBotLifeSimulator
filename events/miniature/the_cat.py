# Miniature: a neighbour's cat notices.

EVENT = {
    "id": "miniature_the_cat",
    "title": "Something With Whiskers",
    "forms": ["miniature"],
    "description": "A neighbour's cat has squeezed in through the window. It was never very interested in you before. It is extremely interested now.",
    "options": [
        {
            "label": "Fight it off with a cocktail stick",
            "description": "Very brave. Very risky.",
            "critical_success": "One well-placed poke on the nose and the cat flees for ever. You feel eight feet tall.",
            "success": "You jab and yell until it gets bored and leaves.",
            "mild_success": "It bats you across the room, then loses interest.",
            "mild_failure": "It takes your cocktail stick and a good swipe at you.",
            "failure": "The cat carries you round the house like a prize before dropping you.",
            "critical_failure": "The cat wins.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "fitness": "+S"},
            "failure_effects": {"health": -25},
            "deadly": "Mistaken for a toy by a neighbour's cat",
        },
        {
            "label": "Hide in a slipper",
            "text_variants": [
                {
                    "conditions": {
                        "cast": {
                            "hamster": {
                                "max": -1,
                            },
                        },
                    },
                    "failure": "Gerald, who hasn't forgotten, points straight at your slipper. In reaches a paw.",
                    "mild_failure": "Gerald tells the cat where you are, for a price, and it drags the slipper into the garden with you in it.",
                },
            ],
            "description": "Smelly, but safe.",
            "critical_success": "The cat gives up at once, and you find a lost ring and a very good nap in the toe.",
            "success": "You wait it out, warm and unseen.",
            "mild_success": "The cat sits on the slipper for an hour, but never finds you.",
            "mild_failure": "The cat drags the slipper into the garden with you in it.",
            "failure": "It reaches in with a paw. You get scratched.",
            "critical_failure": "The cat falls asleep on top of you until nightfall.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": -15, "stress": "+M"},
        },
        {
            "label": "Make friends with it",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pet_cat_four_names",
                                "option": "give_him_the_best_sausage_in_town",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "It's the ginger one with four names, and he remembers the sausage. He purrs like an engine.",
                },
            ],
            "description": "Tickle where you can reach.",
            "critical_success": "The cat adopts you as its kitten and lets you ride on its back all day.",
            "success": "A scratch behind the ear and it purrs like an engine.",
            "mild_success": "It licks you thoroughly and wanders off.",
            "mild_failure": "It licks you until your hair points one way.",
            "failure": "It pretends to be friendly, then pounces.",
            "critical_failure": "It takes you outside and leaves you on someone's doormat as a present.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
        {
            "label": "Let Gerald have a word",
            "description": "He has dealt with cats before. He doesn't say how.",
            "critical_failure": "Negotiations collapse. Gerald escapes through a gap and you don't fit.",
            "failure": "Gerald speaks. The cat listens, then pounces on you instead.",
            "mild_failure": "The talks drag on while the cat sits on you.",
            "mild_success": "Gerald agrees a price, which is your biscuit, and the cat leaves.",
            "success": "Gerald murmurs something from inside his rucksack flap. The cat backs out of the window.",
            "critical_success": "By teatime the cat works for Gerald, and you have a bodyguard with whiskers.",
            "conditions": {
                "cast": {
                    "hamster": {
                        "min": 1,
                    },
                },
            },
            "difficulty": "easy",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
        },
        {
            "label": "Let the cat sniff your quills",
            "key": "let_the_cat_get_a_noseful",
            "description": "Curl up with your spikes out.",
            "critical_failure": "You curl up the wrong way out. The cat finds the soft side.",
            "failure": "It learns to bat you about with a tea towel over its paw.",
            "mild_failure": "It can't bite you, so it sits on the curtains and waits all day.",
            "mild_success": "One sniff, one yelp, and it keeps its distance.",
            "success": "The cat gets a nose full of quills and leaves by the way it came.",
            "critical_success": "The cat flees, and word gets round every cat on the street. You're never bothered again.",
            "conditions": {
                "flags": ["mut_quills"],
            },
            "difficulty": "easy",
            "checks": {
                "health": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "health": -15,
            },
        },
    ],
}
