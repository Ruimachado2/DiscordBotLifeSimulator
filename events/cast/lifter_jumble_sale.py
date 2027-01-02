# Bernadette carries the heavy things for a jumble sale.

EVENT = {
    "id": "cast_lifter_jumble_sale",
    "title": "Many Hands, Two Elbows",
    "weight": 2,
    "conditions": {"flags": ["item_gym"], "cast": {"lifter": "met"}},
    "description": "{lifter} is having a jumble sale to pay to mend the gym roof. She has a piano under one arm and is looking for somewhere to put it.\n\n'Come and help, pet?'",
    "options": [
        {
            "label": "Carry furniture with her",
            "description": "Bend at the knees.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_lifter_spot_you",
                                "outcome": "win",
                                "option": "train_with_her",
                            },
                        ],
                    },
                    "success": "All that training with her pays off. You fill the hall by ten and she squeezes you until something clicks.",
                    "failure": "You wrench your shoulder on a footstool. 'That's not how we practised it, pet,' she says, and fusses all day.",
                },
            ],
            "critical_success": "You shift a whole wardrobe by yourself. {lifter} has to sit down with pride.",
            "success": "Between you, the hall is filled by ten. She squeezes you until something clicks, pleasantly.",
            "mild_success": "You manage the chairs. She manages the rest.",
            "mild_failure": "You get the light end of a sofa and still struggle.",
            "failure": "You wrench your shoulder on a footstool. She fusses over you all day.",
            "critical_failure": "You drop her end of the piano. The note it makes is very long.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+M", "social": "+S"},
            "failure_effects": {"health": "-M"},
            "sets": {"cast": {"lifter": "+1"}},
            "failure_sets": {"cast": {"lifter": "-1"}},
        },
        {
            "label": "Run the cake stall",
            "description": "Guard the flapjacks.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_lifter_passing_the_elbow",
                                "outcome": "win",
                                "option": "cheer_her_on_instead",
                            },
                        ],
                    },
                    "success": "You cheer every sale the way you cheered her melon, and trade is roaring. She slips you something for your trouble.",
                },
            ],
            "critical_success": "You sell every crumb and the roof is paid for twice over. {lifter} gives you a tip and a hug.",
            "success": "A roaring trade. She slips you something for your trouble.",
            "mild_success": "You sell most of it and eat a little.",
            "mild_failure": "The change never adds up.",
            "failure": "A dog gets the sponge. {lifter} says it's nobody's fault, looking at you.",
            "critical_failure": "You knock over the whole table. You pay for the cakes, and she is terribly brave about it.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "sets": {"cast": {"lifter": "+1"}},
            "failure_sets": {"cast": {"lifter": "-1"}},
        },
        {
            "label": "Rummage for a bargain",
            "description": "First pick.",
            "critical_success": "In a teapot you find a wad of notes nobody will claim. {lifter} says finders keepers, you've earned it.",
            "success": "You sell your find to a collector at a tidy profit.",
            "mild_success": "You find a nice scarf and a good mood.",
            "mild_failure": "You buy a jigsaw with a piece missing.",
            "failure": "You haggle too hard with a sweet old man. She saw.",
            "critical_failure": "You buy back something she had saved for a friend. Her lip wobbles.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+L", "success": "+S"},
            "failure_sets": {"cast": {"lifter": "-1"}},
        },
        {
            "label": "Make your excuses",
            "description": "You've only just washed your kit.",
            "critical_success": "She understands entirely and saves you the best cake anyway.",
            "success": "'Another time, pet,' she says, and means it.",
            "mild_success": "She waves you off with her free elbow.",
            "mild_failure": "She says it's fine three times.",
            "failure": "You're spotted an hour later doing nothing much. She is hurt.",
            "critical_failure": "The roof drips on your head at your next session, and only yours.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "failure_sets": {"cast": {"lifter": "-2"}},
        },
        {
            "label": "Buckle on the fridge-lifter's belt",
            "description": "You've earned it. Now use it.",
            "conditions": {
                "flags": [
                    "item_fridge_lifters_belt",
                ],
            },
            "critical_success": "You walk in with the other piano. {lifter} has to be given a chair and a sweet tea, and the town buys tickets to look at you both.",
            "success": "You and she clear the hall in four minutes flat.",
            "mild_success": "The belt does most of it. You do the rest.",
            "mild_failure": "You lift the table with the cakes still on it.",
            "failure": "You lift a man by mistake. He wasn't for sale.",
            "critical_failure": "You lift the roof, the one that needed mending. It doesn't go back quite right, and you chip in.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": -190,
            },
            "sets": {
                "cast": {
                    "lifter": "+2",
                },
                "rep": {
                    "gym_chads": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "lifter": "-1",
                },
            },
        },
    ],
}
