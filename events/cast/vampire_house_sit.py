# A fan of the character, the lonely vampire asks them to house-sit, very late.

EVENT = {
    "id": "cast_vampire_house_sit",
    "title": "A Very Late House-Sit",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 2,
    "conditions": {"cast": {"vampire": {"min": 2}}, "form": ["human"]},
    "description": "At a quarter to three, {vampire} is tapping at the window. He is called away to a funeral (a distant acquaintance, again) and there is nobody else he trusts with the house.\n\nHe holds out a key the length of your forearm.",
    "options": [
        {
            "label": "Do the job properly",
            "description": "Wind the clocks. Water the thistles.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_vampire_phone",
                                "outcome": "big_win",
                                "option": "sit_down_and_teach_him",
                            },
                        ],
                    },
                    "success": "He sends you a message at every clock, beginning 'Dear friend'. You follow the list to the letter and he pays in old coins.",
                    "failure": "The thistles die. He has already heard, by text, with his full titles.",
                },
            ],
            "critical_success": "Every clock strikes together for the first time since 1902. {vampire} is so moved that he gives you an heirloom you can sell for a great deal.",
            "success": "You follow the list to the letter. He pays you in heavy old coins.",
            "mild_success": "You do most of the list. He pays you in slightly fewer coins.",
            "mild_failure": "You miss one clock. He notices before he's through the door.",
            "failure": "The thistles die. They had names.",
            "critical_failure": "You open the curtains to air the place, at noon, onto his favourite armchair. You pay to have it re-covered.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
            "sets": {"cast": {"vampire": "+1"}, "rep": {"vampires": "+1"}},
            "failure_sets": {"cast": {"vampire": "-1"}},
        },
        {
            "label": "Have a look round",
            "description": "Only a small one.",
            "critical_success": "You find a lost portrait behind the wardrobe. He has been looking for it for eighty years and weeps with joy.",
            "success": "You learn a great deal about the last three centuries and put it all back exactly.",
            "mild_success": "You read one diary page. It's mostly about soup he couldn't have.",
            "mild_failure": "A portrait's eyes follow you until you sit down and behave.",
            "failure": "You leave a fingerprint in two hundred years of dust. He knows.",
            "critical_failure": "You get locked in the trunk room until he comes home. The vampires think this is very funny, and very rude.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"vampire": "+1"}},
            "failure_sets": {"cast": {"vampire": "-2"}, "rep": {"vampires": "-1"}},
        },
        {
            "label": "Have people over for board games",
            "description": "The house could do with the noise.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_vampire_board_game",
                                "outcome": "win",
                                "option": "invite_him_in",
                            },
                        ],
                    },
                    "success": "You remember how much that first game meant to him. He returns to a full table and asks, shyly, which colour is free.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_vampire_tuesday_club",
                                "option": "chair_the_meeting",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You hold the Tuesday Club at his house. He returns to find his own snakes and ladders in full swing and asks, shyly, to join.",
                    "failure": "The Tuesday Club meets at his house and an urn is broken. As president, you are held responsible.",
                },
            ],
            "critical_success": "He comes home early to a full table and a chair saved for him. It's the happiest anyone has seen him in an age.",
            "success": "A grand night. He returns to find a game in progress and asks, shyly, to join.",
            "mild_success": "He returns to a mess, but someone deals him in.",
            "mild_failure": "Nobody will stay. The house keeps sighing.",
            "failure": "Someone breaks an urn. He says it was nobody important. He does not say nobody.",
            "critical_failure": "The party wrecks the parlour and you're left with the bill.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "money_lost": {"failure": "-S", "critical_failure": "-L"},
            "sets": {"cast": {"vampire": "+2"}},
            "failure_sets": {"cast": {"vampire": "-2"}},
        },
        {
            "label": "Say it's far too late",
            "description": "It is nearly three.",
            "critical_success": "He realises the hour, is mortified and sends a hamper with his apologies.",
            "success": "He quite understands, and apologises for the window.",
            "mild_success": "He understands. He leaves very slowly.",
            "mild_failure": "He stands in the flower bed, holding the key, a while longer.",
            "failure": "He says of course. It is the 'of course' of someone who is used to it.",
            "critical_failure": "He misses the funeral, waiting for you to change your mind.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_effects": {"happiness": "-S"},
            "failure_sets": {"cast": {"vampire": "-2"}},
        },
    ],
}
