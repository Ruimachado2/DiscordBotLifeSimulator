# The Sunbed Dawn Raid

EVENT = {
    "id": "travel_sunbed_dawn_raid",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Sunbed Dawn Raid",
    "description": (
        "Your hotel has a pool, two hundred guests and forty sunbeds. At "
        "half past five in the morning you look out of the window and see "
        "a line of men in dressing gowns laying out towels like a small "
        "invasion.\n\n"
        "A woman on the second floor is blowing a whistle. It is going to "
        "be a long holiday."
    ),
    "options": [
        {
            "label": "Join the raid",
            "description": "If you can't beat them.",
            "critical_success": "You grab two of the best sunbeds by the pool bar. The woman with the whistle gives you a respectful nod.",
            "success": "You get a sunbed in the shade with a view of the pool. It is wonderful and slightly shameful.",
            "mild_success": "You get a sunbed, though it faces the bins and the kitchen door.",
            "mild_failure": "You arrive at six and every bed is taken, even the broken ones.",
            "failure": "You lay your towel on a bed that turns out to belong to a very big man.",
            "critical_failure": "You slip on the wet tiles, shoot up the ramp on your towel and off the top of the slide tower. You claim one last sunbed, from a great height.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "+XS"},
            "failure_effects": {"health": "-XS"},
            "deadly": "Skidded off the water park's tallest slide wrapped in a towel",
        },
        {
            "label": "Fight the early towels",
            "key": "take_a_stand_against_towel_bagging",
            "description": "A moral stand. In flip-flops.",
            "critical_success": "You make a powerful speech by the pool and the whole hotel takes down its towels. You are cheered and bought a drink.",
            "success": "The manager agrees to a new rule and thanks you. A few guests give you thumbs up.",
            "mild_success": "A sign goes up saying 'Please be reasonable'. Nobody is.",
            "mild_failure": "The whistle woman gives you a very nasty look.",
            "failure": "You are accused of being a spy for a rival hotel.",
            "critical_failure": "You are booed by the dressing gown men and told to leave the pool.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Go to the beach instead",
            "description": "Sand and no sunbeds.",
            "critical_success": "You find a perfect, empty little beach with a tiny cafe that does excellent chips. You are never going back.",
            "success": "The beach is quiet, the sea is warm and your towel is yours alone.",
            "mild_success": "The beach is busy, but you find a patch of sand and an ice cream.",
            "mild_failure": "The beach is stony. You spend the day finding places to put your bag.",
            "failure": "A seagull steals your sandwich and your good mood.",
            "critical_failure": "The tide comes in and takes your flip-flops, your towel and a nice hat.",
            "checks": {"fitness": 1, "health": 1},
            "money_lost": {"critical_failure": "-XS", "failure": "-XS"},
            "effects": {"happiness": "+M", "health": "+XS"},
            "failure_effects": {"stress": "+S"},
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
                    "failure": "A gull steals your sandwich. You could swear you know that gull, and it knows you.",
                }
            ],
        },
        {
            "label": "Sleep in",
            "description": "Holidays are for resting.",
            "critical_success": "You wake at noon, refreshed. The pool has emptied as everyone has gone to lunch, and you have your pick of beds.",
            "success": "You sleep deeply, then find a perfectly good sunbed after lunch.",
            "mild_success": "You wake at ten and get a bed next to a man humming loudly. It could be worse.",
            "mild_failure": "All beds are gone, so you lie on the grass by the car park.",
            "failure": "You sleep in and miss breakfast. The only sunbed left has a broken leg.",
            "critical_failure": "You sleep through lunch, dinner and the fire alarm.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"happiness": "-XS"},
        },
    ],
}
