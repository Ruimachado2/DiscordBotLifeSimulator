# The Secret Gift Exchange

EVENT = {
    "id": "season_festive_secret_gift",
    "season": "festive",
    "weight": 2,
    "title": "The Secret Gift Exchange",
    "description": (
        "December has arrived, and with it the secret gift exchange. Names "
        "have been drawn from a Santa hat, the spending limit is strict "
        "and the rules have been laminated.\n\n"
        "You've drawn the one person nobody knows anything about. They "
        "once described their hobbies as 'mainly standing'. The exchange "
        "is at the Christmas party on Friday."
    ),
    "options": [
        {
            "label": "Hunt down the perfect gift",
            "description": "Research. Lists. A little spying.",
            "critical_success": "You discover they secretly collect tiny ceramic owls and find a rare one in a charity shop. They open it, gasp and hug you for a full minute. You are now best friends.",
            "success": "Your thoughtful gift is just right. They beam, everyone else's presents look lazy by comparison and you glow with festive pride.",
            "mild_success": "Your gift is nice, though they already have three of them. They thank you warmly and say 'you can never have too many'.",
            "mild_failure": "You spend weeks researching and buy them a book about trains. They're terrified of trains. They smile bravely.",
            "failure": "You get so carried away you go well over the spending limit. The organiser gives you a lecture about fairness in front of everyone.",
            "critical_failure": "Your research is so thorough that they spot you going through their bins. You give them a lovely scarf. They give you a look that says 'stay away from me'.",
            "critical_success_sets": {"flags": ["best_friend"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "You discover they secretly collect tiny ceramic owls and find a rare one in a charity shop. They open it, gasp and hug you for a full minute. {friend} is only slightly jealous.",
                }
            ],
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "-S", "social": "+L", "happiness": "+M"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Regift something from the cupboard",
            "description": "Nobody will ever know. Probably.",
            "critical_success": "You regift a dusty box of fancy chocolates and it turns out to be their favourite brand, discontinued years ago. They declare it the best present they've ever received.",
            "success": "The bath salts you got last year are a big hit. Nobody suspects a thing, and you've saved yourself a trip to the shops.",
            "mild_success": "The regift is fine, but you forgot to remove the gift tag. You quickly cross out your name and write 'Love, Santa'.",
            "mild_failure": "You regift a candle. It's the candle they gave you last year. They recognise it immediately.",
            "failure": "You regift a scented candle without checking it. Opening it reveals a card saying 'To you, from Auntie Pam. Happy Christmas 2019'.",
            "critical_failure": "You regift a present that was itself a regift, which was originally from them. The whole party works out what has happened. It is a long silence.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Make something by hand",
            "description": "Homemade gifts come from the heart. And the glue gun.",
            "critical_success": "You knit them a jumper with their face on it. It's somehow stunning. The whole party demands one, and you sell a dozen more before Christmas.",
            "success": "Your homemade jar of spiced biscuits and handwritten card is a huge hit. They keep the card on their fridge until March.",
            "mild_success": "Your handmade snow globe leaks a little, but it's charming. They put it somewhere safe and slightly damp.",
            "mild_failure": "You make them a 'festive tree decoration' out of pine cones. It looks like an angry hedgehog. They thank you nervously.",
            "failure": "Your homemade fudge doesn't set. You hand over a jar of brown soup and insist it's 'drinking fudge'.",
            "critical_failure": "You glue-gun the present together at the party and accidentally glue it to their hand. The rest of the exchange happens with them attached to a bauble.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "critical_success_effects": {"money": "+XL"},
        },
        {
            "label": "Swap names with {friend}",
            "conditions": {"flags": ["best_friend"]},
            "description": "{friend} drew someone much easier. Surely they'll trade.",
            "critical_success": "{friend} swaps without a fuss, and you now have someone easy to buy for. You both find perfect presents and win 'Best Gift' jointly.",
            "success": "{friend} agrees to trade names in return for a mince pie. You get an easy person and a festive season free of panic.",
            "mild_success": "{friend} swaps, but makes you promise to help wrap their presents. All of them. There are many.",
            "mild_failure": "{friend} swaps, but the new name is the organiser. You now have to buy a gift for the strictest person in December.",
            "failure": "The swap is discovered and the laminated rules are read aloud. You and {friend} are banned from drawing names next year.",
            "critical_failure": "The swap goes wrong and you somehow end up buying a present for yourself. You open it in front of everyone. You act surprised. Nobody is fooled.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
        },
    ],
}
