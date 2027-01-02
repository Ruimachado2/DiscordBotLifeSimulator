# Thimbledown: the wasps attack.

EVENT = {
    "id": "thimbledown_wasp_raid",
    "title": "Wasps Over Thimbledown",
    "forms": ["miniature"],
    "place": "thimbledown",
    "weight": 2,
    "description": "A thimble bell starts clanging. Three wasps are coming in over the grass. The little folk grab needles and bottle tops, then all look at you, the biggest person here.",
    "options": [
        {
            "label": "Charge with a darning needle",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thimbledown_ant_column",
                                "option": "hold_the_line",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The hero of the ant column takes up the needle. The wasps have clearly heard, and flee.",
                },
            ],
            "description": "For Thimbledown!",
            "critical_success": "You see off all three wasps single-handed. The village carries you round the square and names you their champion.",
            "success": "You drive the wasps off with great swishes of the needle. Thimbledown has a new hero.",
            "mild_success": "You chase off one wasp while the villagers manage the rest. They still call you a hero.",
            "mild_failure": "You swing, miss and get stung somewhere awkward.",
            "failure": "You're stung twice and dragged indoors by six worried villagers.",
            "critical_failure": "The biggest wasp gets you properly.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": -25},
            "deadly": "Fell to a wasp, defending Thimbledown",
            "sets": {"flags": ["thimbledown_hero"]},
        },
        {
            "label": "Set a jam trap",
            "description": "No wasp can resist.",
            "critical_success": "All three wasps dive into the jar lid and stay there, blissful. The village pays you in its shiniest buttons.",
            "success": "The wasps forget all about the village. You're paid in buttons.",
            "mild_success": "Two go for the jam. The third takes a roof with it, but you still earn a button.",
            "mild_failure": "The wasps eat the jam and ask for more.",
            "failure": "You fall in the jam yourself.",
            "critical_failure": "The jam summons every wasp for a mile. You all hide underground until night.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M", "health": -15},
            "sets": {"flags": ["pocket_buttons"]},
        },
        {
            "label": "Hide in the bottle-top bunker",
            "description": "There's room for one large one.",
            "critical_success": "You keep the little ones calm with stories until it's over, and they adore you for it.",
            "success": "You sit it out safely with the grandmothers, who teach you a card game.",
            "mild_success": "You stick out of the bunker a bit, but nothing happens.",
            "mild_failure": "You don't fit. Your bottom sticks out and everyone talks about it.",
            "failure": "A wasp finds your bottom.",
            "critical_failure": "You get wedged and take the bunker with you when you stand up.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S", "stress": 15},
        },
        {
            "label": "Turn the wasp queen into a frog",
            "description": "Think about how big a frog is, from here.",
            "critical_failure": "The spell bounces off a bottle top. Now you're a very small frog, and then a very large problem.",
            "failure": "You miss and turn a toadstool into a frog, which starts hopping on houses.",
            "mild_failure": "The queen sneezes and carries on.",
            "mild_success": "She turns into a frog the size of a house. It eats the other wasps and, eventually, leaves.",
            "success": "An enormous frog flattens the raid and wanders off. The village calls it a mixed success.",
            "critical_success": "The colossal frog takes a liking to the village and guards it. No wasp ever comes back.",
            "conditions": {
                "flags": ["witch_powers"],
            },
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": 20,
                "health": -15,
            },
        },
        {
            "label": "Call in the ant queen",
            "description": "You're on terms.",
            "critical_success": "Ten thousand ants arrive, the wasps leave the county and the queen says you're even now, for ever.",
            "success": "The ants build a living wall and the wasps give up.",
            "mild_success": "A small squad turns up and sees off one wasp.",
            "mild_failure": "The ants arrive after it's all over and want paying anyway.",
            "failure": "The queen is at lunch.",
            "critical_failure": "The ants and the wasps make a deal, about you.",
            "conditions": {
                "happened": [
                    {
                        "event": "thimbledown_ant_column",
                        "option": "talk_to_the_ant_queen",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"flags": ["thimbledown_hero"]},
        },
    ],
}
