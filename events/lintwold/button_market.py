EVENT = {
    "id": "lintwold_button_market",
    "title": "The Button Market",
    "place": "lintwold",
    "description": (
        "A market has sprung up on a flat lint plain. Stalls made of old "
        "drawers sell everything that ever went missing down the back of "
        "a sofa: keys, coins, remote controls, a single earring. Buttons "
        "are the only money, and you have a pocketful of coins instead."
    ),
    "options": [
        {
            "label": "Swap your coins for buttons",
            "description": "Change your money and go shopping.",
            "critical_success": "Coins are rare treasures here. You get a sack of buttons for a few pennies and buy a lovely woolly cloak with change to spare.",
            "success": "You trade a handful of coins for buttons and buy a hot lint pie. It tastes better than it sounds.",
            "mild_success": "The rate is poor, but you get a few buttons and a warm drink.",
            "mild_failure": "You're swindled by a stallholder who gives you buttons that turn out to be sweets. You eat them.",
            "failure": "A pickpocket moth takes your coins while you're counting the buttons. You end up with neither.",
            "critical_failure": "You hand your coins to what you think is a money-changer. It's a slot machine. Nothing comes out.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "happiness": "+M", "health": "+S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "travel_leftover_coins",
                                "option": "keep_them_for_next_time",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The stallholder is thrilled by your foreign coins from the jar and gives you buttons and a hot lint pie.",
                }
            ],
        },
        {
            "label": "Look for things you've lost",
            "description": "Your house keys. That remote. Your childhood teddy.",
            "critical_success": "You find your childhood teddy, perfectly kept, on a stall. The stallholder gives it to you for free. You hold it all day.",
            "success": "You find the TV remote you lost years ago and the stallholder lets you have it for a smile. It still works.",
            "mild_success": "You find one earring that might be yours. You put it on anyway. It feels like yours now.",
            "mild_failure": "You find your old phone, but it's being used as a doorstop and the stallholder won't part with it.",
            "failure": "Every stall has something that looks like yours. None of them are. You leave in a sad, nostalgic fog.",
            "critical_failure": "You find a box of your old school reports. You read them. 'Easily distracted.' It ruins your day.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "travel_stranger_suitcase"}],
                        "not_happened": [
                            {
                                "event": "travel_stranger_suitcase",
                                "option": "return_it_to_lost_property",
                                "outcome": "win",
                            }
                        ],
                    },
                    "success": "There's a stall of lost luggage. Yours, the real one, is on it, after all this time. The stallholder lets you have your TV remote too.",
                    "failure": "Your real suitcase is there, but it pretends not to know you. You leave in a sad, nostalgic fog.",
                }
            ],
        },
        {
            "label": "Pinch a shiny button",
            "description": "Nobody will miss one button.",
            "critical_success": "You pocket a golden button so smoothly that nobody notices. It turns out to be worth enough to buy the whole market lunch.",
            "success": "You slip a shiny button into your pocket and stroll away. You buy a pie with it. Crime pays, in Lintwold.",
            "mild_success": "You pinch a button. It's plastic. Still, you got away with it.",
            "mild_failure": "The stallholder sees you and makes you work it off sorting buttons by size. Hours of it.",
            "failure": "You're caught by moth police and fined a pocketful of coins. They let you go with a stern flutter.",
            "critical_failure": "The button belongs to the Moth Duchess. You're dragged in front of the whole market and made to apologise in rhyme.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "money": "-S"},
        },
    ],
}
