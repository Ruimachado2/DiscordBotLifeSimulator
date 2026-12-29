# The Last Fan in the Shop

EVENT = {
    "id": "wx_last_fan",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Last Fan in the Shop",
    "description": "A freak heatwave has brought thirty-four degrees and there is one electric fan left in the whole town. You have your hand on it. So does a man in a string vest.",
    "options": [
        {
            "label": "Tug",
            "description": "No surrender.",
            "critical_success": "You win the fan, and the manager is so impressed by the contest that you get it at half price.",
            "success": "The fan is yours. The vest retreats.",
            "mild_success": "You get the fan, he gets the plug.",
            "mild_failure": "He gets the fan, you get the box.",
            "failure": "The fan comes apart and you're both charged for it.",
            "critical_failure": "The pair of you take out a display of garden gnomes. The bill comes to you alone.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "health": "+S",
                "happiness": "+M",
                "money": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
        },
        {
            "label": "Ask the fan who it prefers",
            "description": "It has a face, more or less.",
            "critical_success": "The fan turns to you without being switched on, and has blown your way loyally ever since.",
            "success": "It swivels gently in your direction. The vest accepts the ruling.",
            "mild_success": "It oscillates, fairly, and you agree to alternate days.",
            "mild_failure": "It won't be drawn.",
            "failure": "It blows your hair into your mouth and goes home with him.",
            "critical_failure": "It takes against you, and word gets round the kettles.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "sets": {
                "rep": {
                    "appliances": "+1",
                },
            },
            "failure_sets": {
                "rep": {
                    "appliances": "-1",
                },
            },
        },
        {
            "label": "Sit in the frozen food aisle",
            "description": "Who needs a fan?",
            "critical_success": "Staff give you a chair and a lolly, and your calm among the peas becomes local legend.",
            "success": "A blissful afternoon beside the fish fingers.",
            "mild_success": "Cool enough, until you're asked to move along.",
            "mild_failure": "You catch a chill, in a heatwave, which takes some doing.",
            "failure": "You're shut in a chest freezer lid and come out blue.",
            "critical_failure": "You lean on the shelf and bring down forty tubs of ice cream, all of which you now own.",
            "difficulty": "easy",
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "health": "-S",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wx_freezer_window",
                                "option": "knock_politely",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You spend a blissful afternoon beside the fish fingers, checking each bag for tiny lit windows.",
                    "failure": "You peer too far into a chest freezer looking for tiny windows, get shut in and come out blue.",
                },
            ],
        },
        {
            "label": "Go home to your own hailstone",
            "description": "It's still in the freezer, being cold.",
            "critical_success": "The tiny residents turn their hailstone towards you and blow. You "
            "have never been so comfortable.",
            "success": "You sit with the freezer door open and the little lights on. Bliss.",
            "mild_success": "Cool enough, until they complain about the draught.",
            "mild_failure": "They're asleep, and want the door shut.",
            "failure": "You leave it open too long and they bang on the peas.",
            "critical_failure": "Everything thaws but the hailstone. It's a big shop to replace.",
            "conditions": {
                "happened": [
                    {
                        "event": "wx_freezer_thaw",
                        "option": "hold_an_umbrella_over_the_drips",
                        "outcome": "win",
                    }
                ]
            },
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
