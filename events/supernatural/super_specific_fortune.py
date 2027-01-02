# The Oddly Specific Fortune Teller

EVENT = {
    "id": "super_specific_fortune",
    "title": "The Oddly Specific Fortune Teller",
    "description": (
        "Madame Zelda, a fortune teller at the seaside pier, gazes into her "
        'crystal ball and gasps. "On Tuesday at 4:17pm," she declares, "a '
        "man named Clive will offer you a damp sandwich. Your fate depends "
        'on what you do next."\n\n'
        "It is Tuesday. It is 4:16pm. A man is walking towards you holding "
        "a sandwich. His name badge says CLIVE."
    ),
    "options": [
        {
            "label": "Accept the sandwich",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "manor_the_letter",
                                "option": "sell_it_unseen",
                                "outcome": "win",
                            }
                        ],
                    },
                    "success": "It's Clive, the Clive who bought your manor. The sandwich is damp with moat. It's still superb, and he offers you a share in something.",
                    "mild_success": "It's Clive from the manor sale. He wants to talk about the butler while you chew.",
                    "failure": "It's Clive, who bought Mallowmere off you. The sandwich tastes of moat, and he'd like a word about the ghost.",
                    "critical_failure": "It's Clive from the manor sale. The sandwich is pure moat, and there's a complaint from someone in a tailcoat folded inside it.",
                },
            ],
            "description": "Accept your fate. And cucumber.",
            "critical_success": "It's the best sandwich in Britain. Clive makes you Chief Taster for the afternoon, with a paper crown and an envelope of cash.",
            "success": "You take a bite. It's the best sandwich you've ever eaten. Clive turns out to own a sandwich empire and pays you to be Chief Taster until teatime.",
            "mild_success": "The sandwich is lovely, and Clive pays you to judge three more, mostly in sandwiches. You get a few coins and a lot of bread.",
            "mild_failure": "The sandwich is damp but edible. Clive asks for feedback for twenty minutes. You give it three stars to make him leave.",
            "failure": "The sandwich is exactly as damp as prophesied. You spend the evening regretting it, and Clive follows you home asking for a review.",
            "critical_failure": "The sandwich is damp, the cucumber is warm, and Clive takes your bite as a contract. You spend the whole weekend in his sandwich van, unpaid.",
            "checks": {"health": 1, "happiness": 1},
            "effects": {"happiness": "+M", "money": "+S"},
        },
        {
            "label": "Refuse the sandwich",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "manor_the_letter",
                                "option": "sell_it_unseen",
                                "outcome": "win",
                            }
                        ],
                    },
                    "failure": "You refuse, and Clive looks wounded. 'I took your manor off you,' he says. 'Ghost and all.' Strangers keep offering you wet bread for a month.",
                    "mild_failure": "Clive, late of your manor sale, leaves the sandwich on your bag anyway.",
                },
            ],
            "description": "Say no to fate. Say no to Clive.",
            "critical_success": "You refuse. Madame Zelda faints, Clive bows, and you feel fate politely leave you alone. You walk home whistling.",
            "success": "You refuse. Somewhere, a destiny alarm goes off. Madame Zelda faints. You feel incredibly powerful and spend the week ignoring every horoscope, just to annoy fate.",
            "mild_success": "You refuse and feel powerful, but Clive looks so sad that you buy him a coffee to make up for it.",
            "mild_failure": "You refuse, and for a week every sandwich you buy is slightly damp. Not a curse, exactly. More of a theme.",
            "failure": "You refuse, and the universe does not like it. For the rest of the month, strangers keep appearing to offer you damp sandwiches. All of them are called Clive.",
            "critical_failure": "You refuse, and the sandwich lands face down on your shoe. Seagulls follow you home and wait outside every morning.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "money_lost": {"mild_success": "-XS"},
        },
        {
            "label": "Ask Zelda for more details",
            "description": "Go back for the full forecast.",
            "critical_success": "Zelda gives you raffle numbers, racing tips and the exact minute your bus will arrive. All of it comes true. You buy a bigger bus pass.",
            "success": "Zelda predicts next week's raffle numbers down to the last digit. You win a year's supply of pier doughnuts and a slightly used jet ski.",
            "mild_success": "Zelda predicts you'll find money. You find a fiver in the sand, then lose your sunglasses looking for more.",
            "mild_failure": "Zelda's next prediction is just 'avoid lettuce'. You avoid lettuce all week. Nothing happens. You suspect she made it up.",
            "failure": "Zelda's next prediction is that you will step in something at 4:32pm. You spend all afternoon frozen on a bench. At 4:32pm a seagull drops something on you from above.",
            "critical_failure": "Zelda predicts doom at 4:45pm. You hide under the pier, the tide comes in, and a lifeguard has to rescue you, trying not to laugh.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "happiness": "+S"},
        },
        {
            "label": "Become a fortune teller too",
            "description": "How hard can it be?",
            "critical_success": "Your first prediction comes spectacularly true and the queue stretches down the pier. Zelda offers you a partnership and a matching shawl.",
            "success": "You set up a booth next to Zelda's and announce vague but confident predictions. People love it. Zelda calls you her rival, which is the best compliment you've ever had.",
            "mild_success": "Your predictions are vague enough to work. You make a little money, but Zelda keeps shouting your fortunes before you can.",
            "mild_failure": "Your predictions are so vague that customers ask for refunds. Zelda takes pity and advises you to 'mention a tall stranger'.",
            "failure": "Your first prediction is that a customer will find love. He immediately falls into the sea. Your booth is shut down by the pier management within the hour.",
            "critical_failure": "You predict the pier will stand forever. Within the hour a section falls into the sea with your booth on it. You float home on the sign.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "money": "+XS", "happiness": "+S"},
        },
    ],
}
