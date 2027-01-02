# The Coin Jar Wants to Invest

EVENT = {
    "id": "money_coin_jar_investor",
    "stages": ["young_adult", "adult"],
    "once": True,
    "title": "The Coin Jar Wants to Invest",
    "description": (
        "The old jam jar of coins on your kitchen windowsill has started talking. For years it has been listening to the business news on your radio, and now it has strong opinions. It wants you to take its Â£14.62 and 'make it work'.\n\nIt is wearing tiny glasses that you don't remember buying."
    ),
    "options": [
        {
            "label": "Follow its money tips",
            "key": "follow_its_stock_tips",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "money_hamster_hedge_fund", "option": "invest_a_bit"}
                        ]
                    },
                    "success": "The jar has been studying Sir Nibbles the hamster's wheel. Its choices double your money in a week. It demands a bigger jar.",
                    "failure": "The jar tries to copy Sir Nibbles and goes round in circles. Everything goes into 'Moon Gravel Ltd', which is a man called Tony.",
                }
            ],
            "description": "It's been listening to the radio. It must know something.",
            "critical_success": "The jar's tip is a tiny company making self-buttering toast. It goes huge. The jar now has its own accountant.",
            "success": "The jar chooses well and doubles your money in a week. It demands a bigger jar as a reward.",
            "mild_success": "You make a small profit. The jar takes most of the credit and some of the coins.",
            "mild_failure": "The jar's tip was a company that makes umbrellas for fish. You lose a little and the jar sulks.",
            "failure": "The jar puts everything into 'Moon Gravel Ltd'. Moon Gravel Ltd is a man called Tony and a bucket.",
            "money_lost": {"critical_failure": -200},
            "critical_failure": "The jar loses everything and has a breakdown. It's now just a jar, but it sighs every time you walk past.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "+L", "happiness": "+S"},
            "failure_effects": {"money": "-S", "stress": 15},
        },
        {
            "label": "Spend it on chips",
            "description": "£14.62 buys a lot of chips.",
            "critical_success": "The chip shop is doing a deal. You come home with a feast, a free pickled egg and a new best friend behind the counter.",
            "success": "You buy a mountain of chips and share them with the street. Everyone is happy except the jar, which says you only think about today.",
            "mild_success": "Chips. Lovely chips. The jar won't speak to you for a week, which is honestly a relief.",
            "mild_failure": "The chip shop only takes cards. You come home with a sad pack of crisps from the corner shop.",
            "failure": "A seagull takes the chips out of your hands on the walk home. The jar laughs for an hour.",
            "critical_failure": "Every seagull in the town follows you home. They now live on your roof and expect chips daily.",
            "critical_success_sets": {"flags": ["best_friend"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "The chip shop is doing a deal. You come home with a feast, a free pickled egg and a firm friend behind the counter.",
                }
            ],
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "social": "+S"},
            "money_lost": {
                "mild_failure": "-XS",
                "mild_success": "-XS",
                "success": "-S",
                "critical_success": "-XS",
                "failure": "-XS",
                "critical_failure": "-XS",
            },
        },
        {
            "label": "Put it in a savings account",
            "description": "Sensible. Boring. Safe.",
            "critical_success": "The bank loves a talking jar so much that it gives it a special account that pays a silly amount of extra money. The jar is a perfect customer.",
            "success": "The jar earns a little extra money all the time and calms down a lot. Now it really uses its glasses for reading.",
            "mild_success": "The interest is tiny. The jar calls it 'an insult' but accepts it.",
            "mild_failure": "The bank clerk refuses to deal with a jar. You argue for twenty minutes. You both lose.",
            "failure": "The bank charges a fee for counting coins that's bigger than the coins. The jar is outraged.",
            "critical_failure": "The bank's coin machine eats the jar's money and the jar. The jar is now a customer complaint.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"money": "+S", "stress": "-S"},
        },
    ],
}
