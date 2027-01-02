# Committee Night

EVENT = {
    "id": "allot_committee_night",
    "stages": ["adult", "senior"],
    "title": "Committee Night in the Site Hut",
    "description": (
        "The allotment committee meets to settle the biggest question of all: may a water barrel be blue? The room is split, and everyone is looking at you."
    ),
    "options": [
        {
            "label": "Stand up for blue",
            "conduct": "kind",
            "description": "Let people choose their barrels.",
            "critical_success": "Your speech wins over every last voter. There is talk of a statue of you, painted green.",
            "success": "Blue carries by two votes. The young growers buy you a biscuit.",
            "mild_success": "Blue is permitted, but only dark blue, and only on weekdays.",
            "mild_failure": "The vote is tied and put off until spring. You feel you may not live that long.",
            "failure": "Blue is crushed. Every water barrel you have ever touched will be checked again.",
            "critical_failure": "You are found to have a red watering can. The meeting turns.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "allot_scarecrow",
                                "option": "join_the_queue",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "The scarecrow gave you the nod once, and word has got round. Blue carries by two votes.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "allot_scarecrow_appraisal",
                                "option": "ask_for_a_rise",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "You got a rise out of a sack of straw. A committee is nothing. Blue carries by two votes.",
                    "failure": "Blue is crushed. From someone who got a rise out of straw, the young growers had expected more.",
                },
            ],
        },
        {
            "label": "Stand for chairperson",
            "description": "Seize the little bell.",
            "conditions": {"personality": {"outgoing": {"min": 1}}},
            "critical_success": "Everyone cheers you in as chairperson and the council writes to ask how you manage it.",
            "success": "The bell is yours. You ring it far more than necessary.",
            "mild_success": "You are made deputy, which means doing the chairs.",
            "mild_failure": "You lose to a man who was not present and may be asleep at home.",
            "failure": "Nobody backs you. The silence lasts an age.",
            "critical_failure": "You are voted secretary for life, against your will, and given all the meeting notes since 1981.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "sets": {"rep": {"council": "+1"}},
            "failure_effects": {"stress": 20, "happiness": -15},
        },
        {
            "label": "Eat the biscuits and abstain",
            "description": "You came for the custard creams.",
            "critical_success": "You abstain so wisely that both sides claim you, and each sends round vegetables.",
            "success": "A peaceful evening and nine custard creams.",
            "mild_success": "Some biscuits, some shouting. A fair exchange.",
            "mild_failure": "Only the pink wafers are left.",
            "failure": "Abstaining offends everyone equally.",
            "critical_failure": "You take the last biscuit. It was the chairman's. It is now written in the meeting notes.",
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "allot_slug_delegation",
                                "option": "negotiate_a_treaty",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You have negotiated with slugs; this committee holds no fears. Nine custard creams.",
                }
            ],
        },
        {
            "label": "Speak for the scarecrow",
            "description": "As its assistant.",
            "critical_success": "You read its statement, which is a long rustle, and the water barrel question is settled for many years.",
            "success": "The committee can't argue with management. You go home with its thanks.",
            "mild_success": "They note its views and yours.",
            "mild_failure": "The statement has been partly eaten by a crow.",
            "failure": "The chairman asks whose side you're on.",
            "critical_failure": "The committee votes to unstuff your employer, and you're next on the agenda.",
            "conditions": {
                "not_happened": [
                    {
                        "event": "allot_scarecrow_appraisal",
                        "option": "hand_in_your_notice",
                        "outcome": "win",
                    }
                ],
                "happened": [
                    {"event": "allot_scarecrow_memo", "option": "accept_the_post", "outcome": "win"}
                ],
            },
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"rep": {"council": "+1"}},
        },
    ],
}
