# The Suitcase of Groats

EVENT = {
    "id": "money_mystery_currency",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Suitcase of Groats",
    "description": (
        "Someone has left a suitcase on your doorstep. It is full of banknotes: millions of 'Wobbling Groats', each with a picture of a smiling turnip. You have never heard of a country that uses Groats. A note says only: 'Spend them before Thursday.'\n\nIt's Wednesday."
    ),
    "options": [
        {
            "label": "Try to exchange them at the bank",
            "description": "Someone, somewhere, must take Groats.",
            "critical_success": "The bank manager gasps. Groats are the rarest money on Earth. You walk out with a cheque so big that your knees shake.",
            "success": "After three phone calls, the bank finds out what Groats are worth. It's not much, but it's real money.",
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
            "critical_success": "The suitcase was evidence in an important case. You are given a reward, an official thank you and a Groat in a frame.",
            "success": "The police thank you and give you a small reward for your honesty.",
            "mild_success": "The police take it away. A week later they send you one Groat back as a souvenir.",
            "mild_failure": "The police think it's a prank and give it back. Now you have it again, and it's Thursday.",
            "failure": "The officer counts every Groat by hand, very slowly, while you wait. It takes all day.",
            "critical_failure": "Everyone at the police station loves turnips. They keep the money, and they keep a file on you.",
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
            "critical_success": "A fancy design magazine writes about your Groat wallpaper. Collectors pay a fortune to buy single strips.",
            "success": "The lounge looks fabulous. Visitors love the smiling turnips. You feel very rich, in spirit.",
            "mild_success": "It looks nice, though the turnips seem to follow you with their eyes.",
            "mild_failure": "You run out of glue halfway. Half the room is turnips, half is plain cream paint. It is very odd.",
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
                    "success": "The turnips cover all the holes left by your old shelf. The living room looks wonderful, and you feel very rich, although you have no new money.",
                    "failure": "On Thursday, every Groat turns into blank paper, and all the holes left by the shelf show through.",
                }
            ],
        },
    ],
}
