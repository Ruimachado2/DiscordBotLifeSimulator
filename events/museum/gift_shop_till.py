# Gift Shop Duty

EVENT = {
    "id": "mus_gift_shop_till",
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "Gift Shop Duty",
    "description": "You've been left alone in the museum gift shop with a tray of funny erasers, a very old money drawer and a bus full of tourists arriving.",
    "options": [
        {
            "label": "Work the till",
            "description": "Buttons. So many buttons.",
            "critical_success": "You serve fifty people without a single error. The curator slips you something for your trouble.",
            "success": "You manage the rush and only say 'bear with me' twice.",
            "mild_success": "The queue moves, slowly. A man buys one postcard with enormous suspicion.",
            "mild_failure": "The drawer jams shut with a customer's change inside.",
            "failure": "You ring up a rubber as four thousand pounds and can't undo it.",
            "critical_failure": "The till's drawer shoots out, chips the counter and breaks your favourite pen.",
            "checks": {
                "intelligence": 1,
                "stress": -1,
            },
            "effects": {
                "intelligence": "+S",
                "social": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-XS",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "school_tuck_shop_bank",
                                "option": "open_a_rival_bank",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Anyone who has run a playground bank can run a till. You don't even count on your fingers.",
                    "failure": "You ring up a rubber as four thousand pounds. It was never this hard with fruit pastilles.",
                }
            ],
        },
        {
            "label": "Sell hard",
            "key": "hard_sell",
            "description": "Everyone leaves with a fossil-shaped soap.",
            "critical_success": "You shift every soap in the building, including one from 2004. There's a bonus in it.",
            "success": "Sales soar. The curator calls you a natural.",
            "mild_success": "You sell a few soaps and frighten one pensioner.",
            "mild_failure": "The coach party buys nothing and takes the free leaflets.",
            "failure": "A customer returns a soap, then the whole coach returns theirs.",
            "critical_failure": "You juggle the snow globes to close a sale. You're covering the breakages.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "difficulty": "hard",
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Hide the Open sign",
            "description": "What coach party?",
            "critical_success": "The tourist bus leaves and the museum manager, who hates tourist buses, gives you a look of pure love.",
            "success": "They go to the tea rooms. You read a comic.",
            "mild_success": "Only the driver gets in. He just wants the loo.",
            "mild_failure": "They knock on the glass for twenty minutes, maintaining eye contact.",
            "failure": "The curator comes back round the front with the whole coach behind her.",
            "critical_failure": "You lock yourself in the stockroom with the replica helmets. For hours.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-S",
                "happiness": "+XS",
            },
        },
    ],
}
