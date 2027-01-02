# The Car Boot Haggling Championship

EVENT = {
    "id": "money_car_boot_haggle",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Car Boot Bargaining Contest",
    "description": (
        "The Sunday car boot sale has become the toughest market in the county. You have a five pound note, a carrier bag and a dream. On one table is a dusty painting of a disappointed horse that a man on the telly would probably call 'interesting'.\n\nThe seller is a woman called Doreen, who has never lost an argument about a price."
    ),
    "options": [
        {
            "label": "Bargain with Doreen",
            "key": "haggle_doreen_down",
            "description": "Start at 50p. Stay calm.",
            "critical_success": "You get the painting for 20p and a free teapot. It's a lost masterpiece. An auction house calls by teatime.",
            "success": "You stare at each other for twenty minutes and Doreen gives in. You sell the painting later and make a nice profit.",
            "mild_success": "You get it for a quid. It's worth about two. A small, sweet victory.",
            "mild_failure": "Doreen argues the price up. You pay £8 for a painting marked £5. You are not sure how.",
            "failure": "Doreen sells you the painting, a broken lamp and a box of mystery cables for your whole fiver.",
            "critical_failure": "You leave with nothing, owing Doreen money, and having agreed to help her move house.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-XS"},
        },
        {
            "label": "Sell your own junk instead",
            "description": "Spread out a blanket. Hope for the best.",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_signed_helmet"]},
                    "success": "Just knowing you're keeping the signed helmet makes it easy to part with the rest. You go home with cash and a lovely empty cupboard.",
                    "failure": "It rains. You use the signed helmet to keep your head dry and go home with more junk than you came with.",
                }
            ],
            "critical_success": "A collector buys your old lunchbox for an outrageous sum. You also sell a sock. Just the one.",
            "success": "You clear out years of clutter and go home with cash and a lovely empty cupboard.",
            "mild_success": "You sell a few bits. Mostly to Doreen, who will sell them back to you next week.",
            "mild_failure": "Nobody wants your stuff. A man offers to take it all away for a fiver. You pay him.",
            "failure": "It rains. All your stuff gets wet. You go home with more junk than you came with, somehow.",
            "critical_failure_effects": {"stress": 30},
            "critical_failure": "You accidentally sell your house keys. You wait on the doorstep with a box of soggy board games.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"money": "+S", "stress": "-S"},
        },
        {
            "label": "Just buy a bacon roll",
            "description": "Breakfast is what really matters.",
            "critical_success": "The best bacon roll of your life, and the van gives you a free tea because you 'have a nice face'.",
            "success": "Hot, greasy, perfect. You wander the stalls happily, buying nothing and loving it.",
            "mild_success": "Good roll. Slightly too much brown sauce. No regrets.",
            "mild_failure": "A dog steals half the roll. You share the rest with him. You're friends now, sort of.",
            "failure": "You drip sauce all over a very expensive-looking rug on the next stall. You now own the rug.",
            "critical_failure_effects": {"health": -16},
            "critical_failure": "The bacon van catches fire. Everyone blames the last customer. That's you.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "money_lost": {"failure": "-M"},
        },
    ],
}
