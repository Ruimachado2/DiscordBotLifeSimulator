# The Air Bed Goes Down

EVENT = {
    "id": "camp_deflating_air_bed",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Air Bed Goes Down",
    "description": "Your air bed has a hole somewhere. Every night at about one, you touch down gently on a flint.",
    "options": [
        {
            "label": "Find the hole",
            "description": "Washing-up bowl, soapy water, patience.",
            "critical_success": "You find it, mend it and discover you have a gift. Campers come from all over with soft lilos.",
            "success": "A tiny bubble gives it away. One patch and you're floating again.",
            "mild_success": "You patch a hole. There's clearly at least one more.",
            "mild_failure": "You find the hole by making it much bigger.",
            "failure": "The bowl tips into your sleeping bag.",
            "critical_failure": "The whole bed bursts with a bang that the next village reports to the council.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "health": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "failure_sets": {
                "flags": ["mood_soggy"],
            },
            "text_variants": [
                {
                    "conditions": {
                        "mutations": {
                            "min": 1,
                        },
                    },
                    "success": "Whatever has changed about you lately, it's very good at hearing hisses. One patch and you're floating.",
                },
            ],
        },
        {
            "label": "Buy a new one",
            "description": "The campsite shop sells exactly one.",
            "critical_success": "It's a king-size with a velvet top, mislabelled at pocket-money price, and you sleep like royalty.",
            "success": "Plump, firm and silent. Worth every penny.",
            "mild_success": "It's a child's one shaped like a crocodile, but it holds air.",
            "mild_failure": "You have to blow it up by mouth and see stars.",
            "failure": "It's a paddling pool. You realise halfway through.",
            "critical_failure": "It inflates inside the tent until the tent gives way, and you're charged for the warden's peg.",
            "effects": {
                "money": "-S",
                "health": "+S",
                "happiness": "+S",
            },
            "money_lost": {
                "critical_failure": "-XS",
            },
            "critical_failure_effects": {"stress": 25},
        },
        {
            "label": "Sleep on the ground",
            "description": "People did it for thousands of years.",
            "critical_success": "You wake with the best back you've ever had and a smug air that lasts all week.",
            "success": "Firm, but oddly restful. You stretch like a cat.",
            "mild_success": "You find a position. Only the one.",
            "mild_failure": "A slug shares your pillow.",
            "failure": "You wake shaped like the flint.",
            "critical_failure": "You wake unable to stand and are wheeled to breakfast in the camp barrow.",
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
            "effects": {
                "fitness": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -20,
            },
            "critical_success_sets": {
                "flags": ["mood_smug"],
            },
            "critical_failure_effects": {"health": -25},
        },
    ],
}
