# The Spare Key Hunt

EVENT = {
    "id": "home_spare_key_hunt",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Spare Key Hunt",
    "description": (
        "You are locked out. This is fine, because there is a spare key, "
        "kept in a safe place, which you chose years ago so cleverly "
        "that you can no longer remember it.\n\n"
        "It is starting to drizzle."
    ),
    "options": [
        {
            "label": "Check under the plant pot",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "diy_key_returns", "outcome": "any"}]},
                    "success": "There's a key under the pot. It's your own, and you check twice that it isn't that other one.",
                },
            ],
            "description": "Every burglar's first guess, too.",
            "critical_success": "The key is there, along with a small tin of emergency chocolate you forgot you hid. You were very clever back then.",
            "success": "The key is under the pot, a bit muddy but ready to work.",
            "mild_success": "The key is under the second pot. The first held only a snail.",
            "mild_failure": "No key, but plenty of woodlice. You apologise to them for the disturbance.",
            "failure": "You knock the pot over and the plant lies on the doorstep like a small tragedy.",
            "critical_failure": "The pot cracks, soil goes everywhere and a passing cat adopts the mess as a bed.",
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Climb in through a window",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "park_night_gates",
                                "option": "climb_the_railings",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "After the park railings, a downstairs window is nothing. In you go.",
                },
            ],
            "description": "Slightly criminal. Mostly your own house.",
            "critical_success": "You slide through the window like a ninja. It is the most athletic thing you have ever done.",
            "success": "You wriggle in through the downstairs window with only moderate dignity.",
            "mild_success": "You get in, but only after leaving a trouser leg on the latch.",
            "mild_failure": "You get stuck halfway, hips in, feet out, for a very long minute.",
            "failure": "You land on the kitchen worktop and knock the fruit bowl to the floor.",
            "critical_failure": "You slip off the sill and land in the hydrangea. A neighbour calls out to ask if you are all right.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Ring a friend with a key",
            "description": "That is why friends have keys.",
            "critical_success": "Your friend arrives in minutes with the key and a flask of tea. Friendship has rarely been so warm.",
            "success": "Your friend drops by within the hour and lets you in, laughing.",
            "mild_success": "They are out, but their flatmate lets you in, after asking you a lot of questions.",
            "mild_failure": "They have the key but are in the middle of a long dinner and make you wait.",
            "failure": "They have forgotten where they put your key too. You stand on the pavement together.",
            "critical_failure": "They bring the wrong key and snap it in your lock. Now the problem is a lot bigger.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "{friend} is round in ten minutes with the key, already laughing.",
                    "failure": "{friend} has lost the key, but stays on the step with you in the drizzle. That's something.",
                }
            ],
        },
        {
            "label": "Pay a locksmith",
            "description": "Quick, clean and not cheap.",
            "critical_success": "The locksmith opens the door in nine seconds, charges a fair price and gives you a keyring.",
            "success": "The door is open in minutes. It costs more than it should, but it works.",
            "mild_success": "The locksmith is friendly and a bit slow. The bill is exactly what the phone quoted.",
            "mild_failure": "He quotes you one price and charges another, and blames 'the rain'.",
            "failure": "The locksmith arrives two hours late and drills through your lock for a huge amount of money.",
            "critical_failure": "The locksmith breaks the lock, then the door frame, then tells you the sad news that he doesn't do doors.",
            "checks": {"money": 1},
            "effects": {"money": "-M", "stress": "-M"},
            "failure_effects": {"money": "-M"},
        },
        {
            "label": "Knock and ask the lodger",
            "description": "The goose is in. The goose is always in.",
            "critical_success": "The goose opens the door with a tea towel over one wing and has made you toast. Nobody will believe you.",
            "success": "The goose considers you through the letterbox, then turns the latch. You thank it sincerely.",
            "mild_success": "The goose pushes the key through the flap, after a long pause and a biscuit.",
            "mild_failure": "The goose puts the chain on and looks at you round it.",
            "failure": "The goose draws the curtains. You hear the bath running.",
            "critical_failure": "The goose calls the police about a stranger on the step.",
            "effects": {"stress": "-M"},
            "conditions": {"flags": ["goose_lodger"]},
            "checks": {"social": 1},
            "failure_effects": {"stress": 20},
            "standing": {"critical_success": {"geese": "+1"}},
        },
    ],
}
