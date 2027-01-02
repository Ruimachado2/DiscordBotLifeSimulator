# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   thrift_rain_hat_returns [charity_shop/rain_hat_returns.py]: out_haggle_her on a win (in 3 to 9 days)
# --- End of story links ---

# The Woman Who Haggles

EVENT = {
    "id": "thrift_haggler",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Woman Who Argues Prices",
    "description": "You're looking after the charity shop when a small woman in a plastic rain hat offers you ten pence for a fifteen-pound lamp. She has brought a flask. She has lots of time.",
    "options": [
        {
            "label": "Don't lower the price",
            "key": "hold_your_ground",
            "description": "The money goes to the hospice, madam.",
            "critical_success": "She gives the hospice double, out of pure respect, and tells the whole town you're very strong-willed.",
            "success": "Fifteen pounds, the full price. She nods as if a great match has ended.",
            "mild_success": "You settle on twelve pounds and a mint.",
            "mild_failure": "After an hour you take eight and feel personally defeated.",
            "failure": "You refuse to move for so long that she complains you're rude.",
            "critical_failure": "She leaves with the lamp, two vases and your stool, for ten pence, and you make up the difference.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"social": 1, "stress": -1},
            "difficulty": "hard",
            "money_lost": {"critical_failure": -60},
            "critical_success_sets": {"flags": ["mood_smug"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_first_shift",
                                "option": "master_the_till",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've beaten that sticking till, so a woman in a rain hat doesn't scare you. Fifteen pounds, the full price.",
                }
            ],
        },
        {
            "label": "Argue back harder",
            "key": "out_haggle_her",
            "description": "Start at forty pounds.",
            "critical_success": "You end at fifty and she buys you lunch to learn how you did it.",
            "success": "She comes down to fifteen believing she's won. Flawless.",
            "mild_success": "You meet in the middle and you both say you won.",
            "mild_failure": "You get muddled and start arguing for her price, though you stop just in time.",
            "failure": "She's been doing this since before you were born, and it shows.",
            "critical_failure": "You end by paying her to take the lamp away.",
            "effects": {"intelligence": "+M"},
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Just give it to her",
            "description": "Life's too short.",
            "critical_success": "She's so astonished she bursts into tears, and you're both the better for it. A week later a cake arrives.",
            "success": "She's delighted and slightly disappointed.",
            "mild_success": "She takes it and asks for a bag, a discount on the bag and the flex.",
            "mild_failure": "She now thinks everything is free and helps herself.",
            "failure": "The manageress saw. Head office will be hearing about lamps.",
            "critical_failure": "Word spreads and a queue of rain hats forms round the block.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
    ],
}
