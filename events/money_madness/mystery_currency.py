# The Suitcase of Groats

EVENT = {
    "id": "money_mystery_currency",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Suitcase of Groats",
    "description": (
        "A suitcase has been left on your doorstep. It's full of banknotes: millions of "
        "'Wobbling Groats', with a picture of a smiling turnip on every one. No country "
        "you've heard of uses Groats. A note says only: 'Spend them before Thursday.'\n\n"
        "It's Wednesday."
    ),
    "options": [
        {
            "label": "Try to exchange them at the bank",
            "description": "Someone, somewhere, must take Groats.",
            "critical_success": "The bank manager gasps. Groats are the rarest currency on Earth. You walk out with a cheque that makes your knees wobble.",
            "success": "After three phone calls, the bank finds an exchange rate. It's not much, but it's real money.",
            "mild_success": "The bank exchanges them at one Groat for one penny. You walk out with a few quid and a lot of paperwork.",
            "mild_failure": "The bank keeps the Groats 'for inspection' and gives you a receipt with a turnip on it.",
            "failure": "The bank calls the police. You spend the afternoon explaining turnips to a detective.",
            "critical_failure": "The Groats turn out to be the currency of a small cult who want them back. They're very polite about it. That's the scary part.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+L", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Hand it in to the police",
            "conduct": "honest",
            "description": "It's clearly suspicious. And turnip-y.",
            "critical_success": "The suitcase was evidence in a big case. You're given a reward, a commendation and a framed Groat.",
            "success": "The police thank you and give you a small reward for your honesty.",
            "mild_success": "The police take it away. A week later they send you one Groat back as a souvenir.",
            "mild_failure": "The police think it's a prank and give it back. Now you have it again, and it's Thursday.",
            "failure": "The officer counts every Groat by hand, very slowly, while you wait. It takes all day.",
            "critical_failure": "The police station is entirely staffed by turnip enthusiasts. They keep the cash and you on file.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"money": "+S", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "money_cash_tornado"}]},
                    "success": "The officer remembers the week of the banknote tornado and is delighted to meet money that stays still. A small reward.",
                    "failure": "The officer has seen quite enough loose notes since the tornado. He counts every Groat twice.",
                }
            ],
        },
        {
            "label": "Wallpaper the lounge with them",
            "description": "They're really quite pretty.",
            "critical_success": "Your Groat wallpaper is featured in a fancy design magazine. Collectors pay a fortune to buy individual strips.",
            "success": "The lounge looks fabulous. Visitors love the smiling turnips. You feel very rich, in spirit.",
            "mild_success": "It looks nice, though the turnips seem to follow you with their eyes.",
            "mild_failure": "You run out of paste halfway. Half the room is turnips, half is magnolia. It's unsettling.",
            "failure": "On Thursday, every Groat fades to blank paper at once. Your lounge is now just white.",
            "critical_failure": "On Thursday, every turnip on the wall starts humming. They don't stop. You have to move out for a week.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+XL"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "home_wobbly_shelf", "option": "embrace_the_holes_as_art"}
                        ]
                    },
                    "success": "The turnips cover every one of the shelf holes. The lounge looks fabulous, and you feel very rich, in spirit.",
                    "failure": "On Thursday, every Groat fades to blank paper, and all the holes from the shelf show through.",
                }
            ],
        },
    ],
}
