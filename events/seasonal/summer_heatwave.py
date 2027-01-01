# The Heatwave

EVENT = {
    "id": "season_summer_heatwave",
    "season": "summer",
    "weight": 2,
    "title": "The Heatwave",
    "description": (
        "It's the hottest summer day on record. The pavement is soft, the "
        "birds have stopped bothering and a weather presenter has just "
        "fried an egg on a car bonnet, live, and then cried.\n\n"
        "Your home is an oven. You are the roast. Something must be done."
    ),
    "options": [
        {
            "label": "Head for the beach",
            "description": "You and everyone else in the country.",
            "critical_success": "You find the one empty patch of sand, the sea is perfect and an ice-cream seller parks right next to you. A flawless summer day.",
            "success": "Waves, sunshine and a sandcastle you're genuinely proud of. You come home salty and happy.",
            "mild_success": "Lovely sea, but your towel is so close to the next family's that you're now technically part of their picnic.",
            "mild_failure": "You forget the sun cream. By teatime you're the colour of a postbox and walk like a robot.",
            "failure": "Six hours in a traffic jam to the coast, ten minutes on a crowded beach, and a seagull takes your chips. Then your sandwich. Then your sunglasses.",
            "critical_failure": "You fall asleep on a lilo and wake up a long way out to sea, being politely escorted home by a coastguard and two curious seals. You are very, very pink.",
            "checks": {"health": 1},
            "money_lost": {"failure": "-XS"},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": -15},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sea_gull_grievance",
                                "option": "chase",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "failure": "Six hours of traffic to the coast, and a gull with a long memory takes your chips, sandwich and sunglasses.",
                },
                {
                    "conditions": {
                        "happened": [{"event": "sea_beach_hut", "outcome": "win"}],
                        "not_happened": [
                            {
                                "event": "sea_beach_hut",
                                "option": "rent_it_to_strangers",
                                "outcome": "loss",
                            }
                        ],
                    },
                    "success": "You have Beach Hut 13 to yourself, kettle and all. You come home salty and happy.",
                    "mild_success": "The hut is yours, but so is the queue for the milk. A decent enough day.",
                },
            ],
        },
        {
            "label": "Fill a paddling pool and invite everyone",
            "description": "Street party, but damp.",
            "critical_success": "Your paddling pool becomes the summer's hottest venue. The whole street comes, someone brings a sound system and you are crowned Pool Monarch.",
            "success": "Neighbours, friends and a very happy dog splash around all afternoon. It's the best party the street has ever had.",
            "mild_success": "It's a lovely gathering, though the pool gets a puncture and slowly turns into a very large puddle.",
            "mild_failure": "Only the dog from next door comes. The dog has a brilliant time. You sit on the step, sweating.",
            "failure": "The hosepipe ban is announced the moment you fill the pool. A neighbour reports you. The water board sends a stern letter.",
            "critical_failure": "The pool bursts, floods your garden, then the next garden, and washes a garden gnome all the way to the main road. The neighbours want compensation and the gnome back.",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_hot_tub"]},
                    "success": "You switch the hot tub off, call it a cold tub and invite the street. It's the best party anyone can remember.",
                    "failure": "The hosepipe ban is announced as you top up the hot tub. A neighbour reports you, from inside it.",
                },
            ],
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "standing": {"critical_failure": {"neighbours": "-2"}, "failure": {"neighbours": "-1"}},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Live inside the freezer aisle",
            "description": "The supermarket has air conditioning. The supermarket is home now.",
            "critical_success": "You spend a blissful, chilly afternoon among the frozen peas and the staff find it so funny they give you a free lolly and a fold-out chair.",
            "success": "You browse the freezers for three hours, perfectly cool. You buy one ice lolly. Nobody can prove anything.",
            "mild_success": "It's lovely and cool until the manager starts walking past you every ten minutes. You buy some fish fingers to look legitimate.",
            "mild_failure": "You get politely asked to leave the freezer you were leaning into. Your head was inside it.",
            "failure": "Security escorts you out into the blazing car park, where the tarmac has reached the temperature of the sun.",
            "deadly": "Froze solid in the walk-in freezer, holding a chicken",
            "critical_failure": "You climb into the walk-in freezer for 'just a moment' and the door clicks shut. It's a bank holiday. They find you on Tuesday, frosty and clutching a frozen chicken.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"mild_success": "-XS", "success": "-XS"},
        },
        {
            "label": "Buy a fancy air conditioner",
            "description": "The last one in the shop. It costs more than your dignity.",
            "critical_success": "The air conditioner is a marvel: silent, icy and somehow also plays gentle jazz. Your home becomes a cool little paradise while the world melts.",
            "success": "Cold air at last. You lie in front of it like a contented lizard while the heatwave rages outside.",
            "mild_success": "It cools exactly one corner of one room. You live in that corner now.",
            "mild_failure": "It works, but sounds like a helicopter landing. You're cool, but you can't hear yourself think.",
            "failure": "It blows hot air. The shop says that's 'a feature'. You've paid for a very loud hairdryer.",
            "critical_failure_effects": {"social": -30},
            "critical_failure": "You plug it in and the whole street's power goes out. Everyone knows it was you. Nobody waves at you all summer.",
            "checks": {"money": 1},
            "effects": {"money": "-L", "stress": "-L", "health": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
