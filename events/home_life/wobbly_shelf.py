# Putting Up a Shelf

EVENT = {
    "id": "home_wobbly_shelf",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"living": ["shared", "own_place"]},
    "title": "Putting Up a Shelf",
    "description": (
        "You only wanted to put up one shelf. That was four hours ago.\n\n"
        "There are now eleven holes in the wall, none of them in the same "
        "place. The spirit level says everything is fine, which is a lie. "
        "The shelf is on the floor looking smug. Behind one of the holes, "
        "something is fizzing."
    ),
    "options": [
        {
            "label": "Drill one more hole",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "diy_shelf_of_destiny",
                                "option": "drill_with_confidence",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've done one of these before, for a cactus. The shelf goes up and stays up.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "diy_shelf_of_destiny",
                                "option": "drill_with_confidence",
                                "outcome": "failure",
                            }
                        ]
                    },
                    "failure": "You find something behind the plaster. Again. All your hair stands on end and stays there.",
                },
            ],
            "description": "Twelfth time lucky.",
            "critical_success": "The twelfth hole is perfect. The shelf goes up dead straight. You put a single plant on it and stand back, glowing.",
            "success": "The shelf goes up and stays up. A tiny bit wonky, but it's yours.",
            "mild_success": "The shelf is up. It slopes, so everything you put on it slides gently to the left.",
            "mild_failure": "You drill into the pipe. The wall now has a small, beautiful fountain.",
            "failure": "You drill into something that sparks. All your hair stands on end and stays there for a week.",
            "critical_failure": "You find the one wire the house was hiding.",
            "checks": {"intelligence": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": -30},
            "deadly": "Drilled into the one wire the house was hiding",
            "money_lost": {"critical_failure": "-S", "failure": "-S", "mild_failure": "-S"},
        },
        {
            "label": "Fill the holes and pretend nothing happened",
            "conduct": "shifty",
            "description": "Toothpaste works as filler. Probably.",
            "critical_success": "You fill the holes so neatly with toothpaste that the wall looks better than before. It even smells minty.",
            "success": "The holes are gone. Nobody will ever know. You put the shelf in the cupboard.",
            "mild_success": "Mostly filled. One hole keeps reappearing every morning, but you've decided not to think about it.",
            "mild_failure": "The toothpaste dries and falls out. The wall now has eleven small white freckles.",
            "failure": "The wall is now soft and minty. A mouse has started living in one of the holes.",
            "critical_failure": "You fill the holes with the wrong tube. It was glue. Your hand is now part of the wall, and getting it back takes some of your skin.",
            "critical_failure_effects": {"health": -25, "stress": 25},
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Embrace the holes as art",
            "description": "It's a statement piece now.",
            "critical_success": "A visiting gallery owner sees your wall and buys it. Not a picture of it. The actual wall. You're an artist now.",
            "success": "Your friends think the holes are a deliberate design choice. One of them asks where you got it done. You feel quite the artist.",
            "mild_success": "You hang little pictures on the holes. It's sort of charming.",
            "mild_failure": "Your landlord sees the holes and doesn't think they're art.",
            "failure": "The holes start whistling when the wind blows. All night. A different note each.",
            "critical_failure": "The wall falls down. Behind it is the neighbour, in the bath. He's very calm about it.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"money": "-S"},
            "sets": {"flags": ["mood_inspired"]},
            "money_gained": {"critical_success": "+L"},
            "text_variants": [
                {
                    "conditions": {"flags": ["home_owner"]},
                    "mild_failure": "A visitor sees the holes and doesn't think they're art.",
                }
            ],
        },
        {
            "label": "Call your dad",
            "conditions": {"age": {"max": 59}},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "item_gym",
                        ],
                    },
                    "success": "Your dad finds Big Winston already holding the shelf up, weeping gently. Between them it takes a minute.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_wobbly_shelf",
                            },
                        ],
                    },
                    "success": "Your dad comes round, says 'again?', sighs once and puts the shelf up perfectly.",
                    "failure": "'Again?' says your dad, and drills a hole of his own. Then another. Fourteen holes.",
                },
            ],
            "description": "Every family has someone with all the right tools.",
            "critical_success": "Your dad arrives, puts the shelf up in four minutes, fixes your door and leaves you a casserole. You love your dad.",
            "success": "Your dad comes round, sighs once, and puts the shelf up perfectly. He doesn't even make a joke about it.",
            "mild_success": "Your dad puts it up, but tells the story at every family dinner for the next year.",
            "mild_failure": "Your dad puts the shelf up. Then three more. Then a shed. You only wanted one shelf.",
            "failure": "Your dad drills a hole of his own. Then another. You're now both looking at fourteen holes in silence.",
            "critical_failure": "Your dad falls off the ladder, blames the shelf and refuses to leave until it's 'sorted'. It's been a month.",
            "checks": {"social": 1},
            "effects": {"stress": "-L", "happiness": "+S"},
        },
    ],
}
