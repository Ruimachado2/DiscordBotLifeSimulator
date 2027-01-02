# A Proper Snow

EVENT = {
    "id": "wx_snow_day",
    "title": "A Proper Snow",
    "description": "It snowed properly in the night. The street is white, quiet and completely unmarked, and somebody has to be first.",
    "options": [
        {
            "label": "Build an enormous snowman",
            "description": "With a hat.",
            "critical_success": "The snowman is so magnificent that the street holds a collection to thank you.",
            "success": "A fine figure with a carrot nose, looking very important.",
            "mild_success": "A fine snowman with a slightly small head.",
            "mild_failure": "The head keeps falling off.",
            "failure": "You give yourself a chill and build half a man.",
            "critical_failure": "The head rolls down the hill and through a window.",
            "effects": {
                "happiness": "+L",
                "fitness": "+S",
            },
            "failure_effects": {
                "health": -15,
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Clear everyone's paths",
            "description": "With a coal shovel.",
            "critical_success": "Doors open up and down the street with soup, cake and folded notes.",
            "success": "The whole row is clear and they're very grateful.",
            "mild_success": "You do four paths and collapse.",
            "mild_failure": "You clear the snow onto somebody else's path.",
            "failure": "Your back gives out at number three.",
            "critical_failure": "It refreezes into a perfect skating rink, and the neighbours find out one by one.",
            "effects": {
                "fitness": "+M",
                "social": "+M",
            },
            "failure_effects": {
                "health": -20,
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
            },
            "standing": {
                "success": {
                    "neighbours": "+1",
                },
                "critical_success": {
                    "neighbours": "+2",
                },
                "critical_failure": {
                    "neighbours": "-2",
                },
            },
            "conduct": "kind",
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Sledge on a tea tray",
            "description": "From the very top.",
            "critical_success": "You fly the whole length of the hill to cheers and feel about nine years old for a week.",
            "success": "A glorious swoosh and a soft landing.",
            "mild_success": "A short ride on a slow tray.",
            "mild_failure": "The tray goes without you.",
            "failure": "You meet a post box.",
            "critical_failure": "You shoot across the bottom road and through the ice on a barrel of rainwater, and it's some time before your legs work again.",
            "critical_failure_effects": {"health": -30},
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "health": -25,
            },
            "difficulty": "hard",
            "checks": {
                "health": 1,
            },
        },
        {
            "label": "Watch from the window",
            "description": "With cocoa.",
            "critical_success": "A perfect day of cocoa, toast and finding money down the back of the chair.",
            "success": "Warm, happy and very pleased with yourself.",
            "mild_success": "The window steams up.",
            "mild_failure": "You've run out of cocoa.",
            "failure": "A snowball hits the glass so hard you spill the lot.",
            "critical_failure": "The boiler breaks, costs a fortune to fix and you watch the snow from inside your coat.",
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
                "health": "-XS",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "difficulty": "easy",
        },
    ],
}
