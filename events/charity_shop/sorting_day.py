# Forty Sacks

EVENT = {
    "id": "thrift_sorting_sacks",
    "title": "Forty Sacks",
    "description": "A lorry has delivered forty sacks of donations to a shop with one volunteer, and she is looking at you through the window with great hope.",
    "options": [
        {
            "label": "Sort the lot",
            "description": "Roll up your sleeves.",
            "critical_success": "In the last sack is a painting worth a lot of money, and the shop insists that you get a share.",
            "success": "Done by teatime, and she gives you a little money.",
            "mild_success": "You get through half.",
            "mild_failure": "You sort one sack into the same sack.",
            "failure": "Your back gives out at sack nine.",
            "critical_failure": "The mountain of bags falls on you, and then the shelf of china. They find you on Thursday and nearly put a two pound price on you.",
            "effects": {
                "fitness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "health": -25,
                "stress": 15,
            },
            "money_gained": {
                "critical_success": "+L",
                "success": "+XS",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "conduct": "kind",
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
            "deadly": "Buried by the mountain of donated things",
        },
        {
            "label": "Set up a system",
            "description": "With chalk.",
            "critical_success": "Your system is so good that three other shops pay to copy it.",
            "success": "Coats here, books there, strange things in the middle. Wonderful.",
            "mild_success": "It works until the pile of strange things gets too big.",
            "mild_failure": "Nobody else understands the chalk.",
            "failure": "It rains and the chalk runs.",
            "critical_failure": "You sell the volunteer's own coat, and handbag, by mistake.",
            "effects": {
                "intelligence": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Choose first, as your pay",
            "key": "take_first_pick_as_payment",
            "description": "Before anyone else sees.",
            "critical_success": "You come away with a genuine antique and sell it that afternoon.",
            "success": "A very smart coat for nothing.",
            "mild_success": "A jigsaw with most of its pieces.",
            "mild_failure": "She watches you closely and you take a mug.",
            "failure": "You're caught with a sack over your shoulder.",
            "critical_failure": "The whole town hears that you rob charity shops.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "social": "-M",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "standing": {
                "critical_failure": {
                    "neighbours": "-2",
                },
            },
            "conduct": "selfish",
        },
        {
            "label": "Wave and walk on",
            "description": "You have a bus.",
            "critical_success": "The bus is full of cheerful people and you find a tenner under your seat.",
            "success": "A clean getaway.",
            "mild_success": "She looks a bit sad.",
            "mild_failure": "The bus is late and she keeps looking.",
            "failure": "The bus doesn't come at all, and you wait beside the window.",
            "critical_failure": "You trip over a sack while waving.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "happiness": "-S",
                "health": "-XS",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
