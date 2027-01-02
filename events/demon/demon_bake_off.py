# Pib, the mischievous demon (data/demon.py), has taken up baking.

EVENT = {
    "id": "demon_bake_off",
    "title": "Pib Has Taken Up Baking",
    "description": (
        "The kitchen is white with flour and the oven is glowing a worrying shade of "
        "purple. Pib is wearing an apron that says KISS THE COOK, which nobody is "
        "going to do. 'I'm entering a bake-off,' he announces. 'I need a taster, an "
        "assistant and an alibi.'"
    ),
    "conditions": {"flags": ["demon_haunting"]},
    "options": [
        {
            "label": "Be the official taster",
            "description": "How bad can a demon's sponge cake be?",
            "critical_success": "It's the finest Victoria sponge you've ever eaten. Pib wins the bake-off and gives you the rosette, because 'red isn't my colour'.",
            "success": "The scones are light, warm and only faintly smoking. You have four.",
            "mild_success": "The flapjack is nice, once you pick out the brimstone.",
            "mild_failure": "The custard tart is spicy. Not ginger spicy. Volcano spicy.",
            "failure": "The cupcakes are filled with something that wriggles. You eat one before you notice.",
            "critical_failure": "The gingerbread man gets up off the plate, calls you a coward and runs away. You chase him and lose.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_guard_the_icing",
                                "option": "test_a_tiny_corner",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You're a practised taster of cakes that aren't yours. You declare it excellent, and survive.",
                },
            ],
        },
        {
            "label": "Be his assistant",
            "text_variants": [
                {
                    "conditions": {
                        "experiences": ["master_baker"],
                    },
                    "success": "A master baker in the kitchen. Pib does exactly as he's told, for once, and calls you 'chef' all day.",
                    "failure": "You tell him the bottom of his cake is soggy, like a professional. He takes it extremely badly.",
                },
            ],
            "description": "Somebody has to read the recipe out loud.",
            "critical_success": "You and Pib make a tall tower of cream buns together. He wipes away a tiny tear and says you're 'not bad, for a mortal'.",
            "success": "You keep him to the recipe and the bread rises beautifully. So does your mood.",
            "mild_success": "The loaf is a bit flat, but you had a laugh making it, and he only swore at the yeast twice.",
            "mild_failure": "He keeps adding 'a pinch of chaos'. The bread comes out square, then rolls under the fridge.",
            "failure": "He blames you for the soggy cake bottom, loudly, for the rest of the day.",
            "critical_failure": "The oven opens a small portal. A very confused baker from 1743 steps out and asks for his tray back.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Sell the bakes at the school fair",
            "description": "Demon brownies, two for a pound. No questions.",
            "critical_success": "The brownies sell out in ten minutes and the head teacher orders a hundred more. You and Pib split the money, mostly fairly.",
            "success": "A queue forms round the playground. The lemon drizzle is a hit and the till is full.",
            "mild_success": "You sell a few. The fudge goes well. The 'mystery tart' does not.",
            "mild_failure": "Everything sells, but one batch makes the leader of the parents' group talk in strange languages. You give refunds.",
            "failure": "The cakes hiss at the children. The stall is closed by a very stern dinner lady.",
            "critical_failure": "The meringues float off into the sky, and the fair's insurance doesn't cover levitating pudding. You pay for the bouncy castle.",
            "checks": {"social": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"money": "-S", "social": "-S"},
        },
        {
            "label": "Hide the oven gloves",
            "description": "No gloves, no baking. Simple.",
            "critical_success": "Pib searches for an hour, gives up, and has a quiet sit-down with a cup of tea instead. So do you. It's lovely.",
            "success": "No gloves, no bake-off. Pib sulks, but the kitchen stays in one piece.",
            "mild_success": "He bakes with tea towels instead, but only one small batch, and he tidies up after.",
            "mild_failure": "He uses your best jumper as an oven glove. It has a scorch mark shaped like him now.",
            "failure": "He finds the gloves, and also everything else you've ever hidden, and reads your old diaries aloud.",
            "critical_failure": "He bakes with his bare hands out of spite. The smoke alarm goes off all night and so does he.",
            "difficulty": "easy",
            "checks": {"intelligence": 1},
            "money_lost": {"mild_failure": "-XS"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
    ],
}
