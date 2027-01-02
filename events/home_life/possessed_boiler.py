# The Boiler Has Demands

EVENT = {
    "id": "home_possessed_boiler",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"living": ["shared", "own_place"]},
    "title": "The Boiler Has Demands",
    "description": (
        "The boiler has started talking. Its voice is deep and echoing and "
        "comes out of every radiator at once.\n\n"
        "'I REQUIRE TRIBUTE,' it says. 'OR THERE WILL BE NO HOT WATER.' It "
        "has already turned the shower ice cold as a demonstration. The "
        "pilot light is glowing red, like an eye."
    ),
    "options": [
        {
            "label": "Fix it yourself",
            "description": "A spanner and a video tutorial. How hard can it be?",
            "critical_success": "You fix the boiler and exorcise it in one go. It thanks you, then runs so perfectly and so silently that you almost miss it.",
            "success": "You tighten a valve and the voice stops. The water's hot. You feel like a wizard. The other appliances watch you warily.",
            "mild_success": "The boiler works, but it hums a menacing tune whenever you run a bath.",
            "mild_failure": "You let the air out of a radiator and it sprays back at you. The living room is soggy and smells of pennies.",
            "failure": "The boiler fights back with a jet of scalding steam. You're on the floor, pink and shaken.",
            "critical_failure": "You lose a fight with a possessed boiler. The boiler is still talking about it.",
            "checks": {"intelligence": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"money": "+M", "happiness": "+M"},
            "failure_effects": {"health": -25, "stress": 20},
            "deadly": "Lost a fight with a possessed boiler",
            "sets": {"rep": {"appliances": "-1"}},
        },
        {
            "label": "Offer it tribute",
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "pet_toaster",
                        ],
                    },
                    "mild_success": "The boiler wanted a bigger plate than that, but Crumbles spoke up for you. Lukewarm.",
                    "success": "Crumbles hums something low through the pipes, appliance to appliance. The boiler takes the biscuits and gives you the hot water.",
                    "critical_success": "Crumbles says you're all right. The boiler is so touched that any friend of a toaster gets baths for life.",
                },
                {
                    "conditions": {
                        "flags": [
                            "toaster_grudge",
                        ],
                    },
                    "mild_failure": "The boiler has been talking to a certain toaster. It takes the biscuits and gives you lukewarm.",
                    "failure": "'CRUMBLES SENDS ITS REGARDS,' says every radiator. It wanted a sacrifice. You gave it a bourbon. The kitchen floods.",
                    "critical_failure": "Crumbles has told it everything. The boiler eats your tribute, your slippers and your dignity, in that order.",
                },
            ],
            "description": "It probably wants biscuits. Everyone wants biscuits.",
            "critical_success": "The boiler accepts a custard cream and declares you its chosen one. Your showers are hot, powerful and faintly holy.",
            "success": "The boiler accepts a plate of biscuits and returns the hot water. It's a fair deal, and the other appliances take note.",
            "mild_success": "It takes the biscuits, but only gives you warm water. Lukewarm worship, lukewarm results.",
            "mild_failure": "It takes the biscuits and demands more. You're now on a biscuit rota with a boiler.",
            "failure": "It wanted a sacrifice. You gave it a bourbon. It's insulted and the kitchen floods.",
            "critical_failure": "The boiler takes your biscuits, your crisps and your best jumper. It wears the jumper. You don't know how.",
            "checks": {"happiness": 1, "social": 1},
            "difficulty": "easy",
            "money_lost": {"critical_failure": "-XS", "failure": "-S"},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"appliances": "+1"}},
        },
        {
            "label": "Call a plumber",
            "description": "A professional. With a van.",
            "critical_success": "The plumber has seen this before. He says some words in Latin, tightens one nut and knocks a bit off the bill.",
            "success": "The plumber fixes it, though he asks you never to mention what he saw in the airing cupboard.",
            "mild_success": "The plumber fixes it, but now the boiler only speaks to him. He's quite flattered.",
            "mild_failure": "The plumber runs out of the house screaming. He doesn't refund the call-out fee.",
            "failure": "The plumber joins the boiler's side. They both demand tribute now.",
            "critical_failure": "The plumber and the boiler start a podcast. It's very popular. You get no royalties.",
            "checks": {"money": 1},
            "effects": {"money": "-M", "stress": "-L"},
        },
        {
            "label": "Live without hot water",
            "description": "Cold showers are good for you. Apparently.",
            "critical_success": "Cold showers make you feel incredible. Your skin glows. Your health soars. The boiler is furious and gives up.",
            "success": "You get used to cold showers. You feel fresh and alive. The boiler sulks quietly.",
            "mild_success": "Cold showers are hard, but you're stubborn. The boiler gives up first, mostly.",
            "mild_failure": "You catch a cold. The boiler laughs every time you sneeze.",
            "failure": "You catch a dreadful chill. The boiler laughs from every radiator.",
            "critical_failure": "You hold out so long that the boiler gets lonely and moves into the neighbour's house. It turns out you needed it.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"fitness": "+S", "health": "+S"},
            "failure_effects": {"health": -20},
        },
        {
            "label": "Let Crumbles talk to it",
            "description": "Appliance to appliance.",
            "critical_failure": "They talk in pings and clanks, then both turn on you. Cold showers and burnt toast, all week.",
            "failure": "Crumbles comes back on the boiler's side. It's bath night for nobody.",
            "mild_failure": "They talk about guarantees for an hour. The water is only a bit warm.",
            "mild_success": "Crumbles gets you hot water on weekdays.",
            "success": "A few warm words and a slice of toast for the pilot light. The hot water is back.",
            "critical_success": "The two of them are old friends now. The house is warm, the toast is perfect and you've never felt so looked after.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "conditions": {
                "flags": [
                    "pet_toaster",
                ],
            },
        },
    ],
}
