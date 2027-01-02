# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   money_golden_pheasant [money_madness/golden_pheasant.py]: move_the_pot_to_a_better_savings_account on high failure (in 3 to 9 days)
# --- End of story links ---

# The Round-Up Savings Pot

EVENT = {
    "id": "money_round_up_savings",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Round-Up Pot",
    "description": "Your banking app has been quietly rounding up everything you buy to the next pound and saving the extra. You open it for the first time in a year.\n\nThe savings are much more than you expected, and a message pops up asking 'Treat Yourself?'.",
    "options": [
        {
            "label": "Leave it to grow",
            "description": "Waiting is a good thing.",
            "critical_success": "The savings have been quietly earning extra money all year. For once, you are a person with savings.",
            "success": "You leave it be. It is a very peaceful feeling, like having a secret hedgehog.",
            "mild_success": "You leave it, but you check it four times a day, which is not very patient.",
            "mild_failure": "You leave it, and the bank adds a small fee for being 'idle'.",
            "failure": "You leave it, and then notice that the app has been taking money for one regular bill three times.",
            "critical_failure": "You leave it, and then forget the password. The pot is now a mystery with your name on it.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "money_coin_jar_investor"}]},
                    "success": "You leave it be. No talking jar, no money tips. It is a very peaceful way to have money.",
                },
            ],
        },
        {
            "label": "Treat yourself",
            "description": "The app suggested it.",
            "critical_success": "You buy a thing you actually love, and a sale makes it half price. The glow lasts all week.",
            "success": "You spend the lot on something silly and brilliant. It is all worth it.",
            "mild_success": "You spend a bit on cake and a bit on guilt. About even.",
            "mild_failure": "The treat turns out to be a slightly smaller version of what you wanted.",
            "failure": "You buy a very comfy chair that turns out to be a very loud one.",
            "critical_failure": "The treat is an unusually large inflatable flamingo that you cannot get home or get rid of.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "money": "-S"},
        },
        {
            "label": "Move the pot to a better savings account",
            "description": "There is a whole page of rates to read.",
            "critical_success": "You find such a good account that the bank sends a worried email. For a little while, you are a money genius.",
            "success": "A modest, sensible move. The pot grows faster and you feel quietly smug.",
            "mild_success": "The move works, but takes an evening and a confusing quiz.",
            "mild_failure": "The new account needs you to lock the money up for eight years, which you only read at the end.",
            "failure": "You pick the account with the best name, not the best rate. It is called Golden Pheasant.",
            "critical_failure": "The new bank has a mistake in its account numbers and your savings go to somebody's very happy aunt.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"money": "+S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "money_dragon_tax_return"}]},
                    "success": "A sensible move. You once did a tax form for a dragon, so you read all the small print without fear. You feel quietly pleased with yourself.",
                },
            ],
        },
        {
            "label": "Spend it on a round-number challenge",
            "description": "Buy things that end in ninety-nine pence.",
            "critical_success": "Every price ends in 99p and so every round-up is a penny. You save a fortune by accident.",
            "success": "A fun game that mostly works. You learn that most prices are cruel.",
            "mild_success": "You find three items that round to exactly nothing. You celebrate with an oat bar.",
            "mild_failure": "The experiment makes you buy things you don't need, to the penny.",
            "failure": "You spend all day looking at prices and forget to eat.",
            "critical_failure": "The shop assistant calls security for staring at a price tag for forty minutes.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "money_lost": {"mild_failure": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
