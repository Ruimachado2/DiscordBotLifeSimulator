# The Jet-Powered Shopping Trolley

EVENT = {
    "id": "invent_jet_trolley",
    "title": "The Jet-Powered Shopping Trolley",
    "description": (
        "You've strapped a leaf blower, two fire extinguishers and a "
        "firework called 'The Neighbour Bother 3000' to a shopping trolley.\n\n"
        "The trolley is twitching. It wants to go. Some lads from the "
        "estate have already heard about it and are lining up at the top "
        "of the hill with their own trolleys."
    ),
    "stages": ["teen", "young_adult"],
    "options": [
        {
            "label": "Enter the drag race",
            "description": "Down the hill, past the chippy, first to the roundabout.",
            "critical_success": "You break the sound barrier outside the chippy. You win by a mile and the lads carry you home on their shoulders.",
            "success": "You win by a trolley's length. The chippy gives you free chips for life, or at least for the week.",
            "mild_success": "You come second, but your trolley's the only one still in one piece.",
            "mild_failure": "The firework goes off early and you go round the roundabout eleven times.",
            "failure": "You hit a speed bump at full thrust and fly into the canal. The ducks are judging you.",
            "critical_failure": "You lose control at the bottom of the hill and go straight through the chippy window. Then the back wall.",
            "checks": {"fitness": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L", "stress": "+S"},
            "failure_effects": {"health": "-XL"},
            "sets": {"flags": ["mood_viral"]},
            "deadly": "Lost a drag race in a jet-powered shopping trolley",
            "money_lost": {"critical_failure": "-M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "dare_trolley_hill",
                                "option": "ride_it_down",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "Nobody who took that hill the way you did was going to lose. Free chips, at least for the week.",
                    "failure": "The hill had no thrust. This does. You leave the speed bump and join the canal.",
                },
            ],
        },
        {
            "label": "Use it to do the weekly shop",
            "description": "Practical. Terrifying. Very fast.",
            "critical_success": "You do the whole shop in ninety seconds. The supermarket offers you a job as their 'express delivery service'.",
            "success": "You get round the supermarket in three minutes, with a slight smell of burning but everything on the list.",
            "mild_success": "You get the shopping, but the eggs are now scrambled. On purpose, you say.",
            "mild_failure": "You knock over a tower of tinned peaches. The tins roll for a long time.",
            "failure": "You're banned from the supermarket. There's a photo of you behind the till.",
            "critical_failure": "The trolley takes off down the freezer aisle and out through the fire exit with all the frozen peas.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Sell it to the lads",
            "conduct": "selfish",
            "description": "Let someone else take the risk.",
            "critical_success": "A bidding war breaks out. You sell it for an absurd sum and three of them ask you to build them one each.",
            "success": "You sell it for a decent bit of cash and a bag of crisps.",
            "mild_success": "You sell it for a fiver and a slightly used bike lock.",
            "mild_failure": "They pay you in buttons. You only notice when they've gone.",
            "failure": "The buyer crashes it into your mum's car. Your mum knows exactly who built it.",
            "critical_failure": "The trolley goes off on its own during the sale and lands on the police station roof. They have your name.",
            "checks": {"social": 1},
            "effects": {"money": "+M", "social": "+S"},
        },
        {
            "label": "Take it apart again",
            "description": "Fire extinguishers are for fires.",
            "critical_success": "You take it apart so neatly that you learn exactly how jet engines work. A college offers you a place on the spot.",
            "success": "You dismantle it safely and put the trolley back at the shop. You feel quite responsible.",
            "mild_success": "You get it mostly apart. The firework is now in the shed. It's fine. It's probably fine.",
            "mild_failure": "A fire extinguisher goes off. You're white and foamy for the rest of the day.",
            "failure": "The firework goes off in the shed. The shed is now on the other side of the street.",
            "critical_failure": "Taking it apart somehow makes it faster. It leaves without you.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "easy",
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"health": "-S"},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Add indicators and drive it",
            "description": "Mirror, signal, ignite.",
            "critical_success": "You drive it so beautifully that a man from a car firm offers to buy the idea.",
            "success": "A smooth, legal-looking run to the shops and back.",
            "mild_success": "You signal left and go straight on.",
            "mild_failure": "It won't go slower than 'very fast', so you sit holding the brake.",
            "failure": "You clip the postbox while checking your mirror.",
            "critical_failure": "You reverse it into the chip shop and pay for the glass.",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "conditions": {"experiences": ["driving"]},
        },
    ],
}
