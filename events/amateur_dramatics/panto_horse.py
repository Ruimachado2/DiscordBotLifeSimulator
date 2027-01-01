# The Back End of the Horse

EVENT = {
    "id": "play_panto_horse",
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Back End of the Horse",
    "description": "The panto horse is short of a back half. The front half is already in costume and very keen.",
    "options": [
        {
            "label": "Be the back legs",
            "description": "Art requires sacrifice.",
            "critical_success": "The horse does a flawless tap routine. It gets its own fan club, and half of it is yours.",
            "success": "A lively horse. Nobody can tell you hated it.",
            "mild_success": "The horse walks, mostly in one direction.",
            "mild_failure": "The front half has had beans.",
            "failure": "The horse splits in the middle during the big number.",
            "critical_failure": "The horse goes off the stage into the raffle table, and you're the half that's recognised.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": "-S",
            },
            "failure_sets": {
                "flags": [
                    "mood_humiliated",
                ],
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rebel_trolley_derby",
                                "option": "be_the_pusher_not_the_rider",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've pushed a trolley down Gallows Hill. Pushing a horse is nothing.",
                    "failure": "You give it a trolley derby shove and the horse splits in the middle.",
                }
            ],
            "critical_failure_effects": {"health": -20, "social": -15},
        },
        {
            "label": "Fight for the front",
            "description": "Faces get applause.",
            "critical_success": "You wrest the head away and give a performance of such horse that grown men sob.",
            "success": "The head is yours. You whinny with real conviction.",
            "mild_success": "You take turns, which is visible.",
            "mild_failure": "The front half locks itself in the toilet with the head.",
            "failure": "The head comes off in the tussle and children cry.",
            "critical_failure": "The director sacks you both and the horse is played by a clothes airer, better.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "difficulty": "hard",
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Sell interval sweets",
            "description": "Somebody must.",
            "critical_success": "You sell out in four minutes and the society insists you keep a share.",
            "success": "Brisk business in mint humbugs.",
            "mild_success": "You sell some and eat the difference.",
            "mild_failure": "Your tray strap snaps.",
            "failure": "Your tray launches into row B.",
            "critical_failure": "You give the wrong change all night and make it up yourself.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "social": "+S",
                "money": "+XS",
            },
            "difficulty": "easy",
            "money_lost": {
                "critical_failure": "-S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "school_bake_sale_flapjacks",
                                "option": "run_the_stall_instead",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You work row B like a school bake sale. Not a humbug is left.",
                    "failure": "You try your bake sale patter and your tray launches into row B.",
                }
            ],
        },
    ],
}
