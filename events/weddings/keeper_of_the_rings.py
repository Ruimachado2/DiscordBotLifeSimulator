# Keeper of the Rings

EVENT = {
    "id": "wed_keeper_of_the_rings",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Keeper of the Rings",
    "description": "You've been trusted with the rings until the vows. There is an hour to go, and your only pocket has a hole in it.",
    "options": [
        {
            "label": "Wear them on your thumbs",
            "description": "Impossible to lose.",
            "critical_success": "They slide off at just the right moment, shining. You're told you did it better than any page boy in history.",
            "success": "Safe, sound and handed over on time.",
            "mild_success": "One comes off easily. The other needs butter.",
            "mild_failure": "Both are stuck. The couple exchange your whole hand for a moment.",
            "failure": "Your thumbs swell and the vows are postponed for a bucket of ice.",
            "critical_failure": "They only come off at the jeweller's, with a saw, at your expense.",
            "checks": {"health": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Hide them in a sausage roll",
            "description": "Nobody would look there.",
            "critical_success": "A stroke of genius. You produce them from the pastry to a standing ovation.",
            "success": "They come out a bit flaky but perfectly fine.",
            "mild_success": "You find them in the third sausage roll you check.",
            "mild_failure": "Somebody eats the sausage roll. You wait, anxiously, with them.",
            "failure": "The plate is cleared and you go through the bins in your best clothes.",
            "critical_failure": "A goose takes the sausage roll and looks you in the eye as it leaves.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"happiness": -20},
            "failure_sets": {"flags": ["mood_paranoid"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_goose_at_the_bar",
                                "option": "serve_it_politely",
                                "outcome": "win",
                            },
                        ],
                    },
                    "critical_failure": "A goose takes the sausage roll, and not even your good name at the Ferret makes it look sorry.",
                },
            ],
        },
        {
            "label": "Hold them in your fist",
            "description": "For the whole hour.",
            "critical_success": "Your grip is noted and admired. The groom gives you a note from his wallet.",
            "success": "Your hand aches, but the rings are there.",
            "mild_success": "You hand over one ring and, after a search, the other.",
            "mild_failure": "You wave at someone and have to crawl under the pews.",
            "failure": "One rolls down a drain. A curtain ring is used instead.",
            "critical_failure": "Both go down the drain, and you have to pay for new ones.",
            "checks": {"stress": -1},
            "effects": {"fitness": "+XS", "social": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": -240},
        },
    ],
}
