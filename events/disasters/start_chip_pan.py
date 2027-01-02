# Can start a spreading fire (data/disasters.py).

EVENT = {
    "id": "disaster_start_chip_pan",
    "title": "The Chip Pan Is Smoking",
    "description": (
        "You turned the chip pan on twenty minutes ago and then got distracted by a "
        "video of a cat playing the piano. The kitchen is now quite smoky. A small, "
        "cheerful flame is dancing on the top of the oil.\n\n"
        "It's only a small flame. For now."
    ),
    "options": [
        {
            "label": "Throw a damp tea towel over it",
            "description": "The safe way. You saw it on a leaflet once.",
            "critical_success": "Perfect. The flame goes out, and the chips are somehow perfect too. You eat them, very pleased with yourself.",
            "success": "The tea towel smothers the flame. Crisis over. No chips, though.",
            "mild_success": "It goes out, after singeing the tea towel and one eyebrow. Close.",
            "mild_failure": "The tea towel catches fire too. Now there are two fires. They're spreading.",
            "failure": "The tea towel is bone dry. Whoosh. The kitchen is on fire.",
            "critical_failure": "You knock the pan over. The fire runs across the kitchen floor like it's late for something.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["disaster_fire"]},
        },
        {
            "label": "Throw water on it",
            "description": "Fire. Water. Simple.",
            "critical_success": "By some miracle of physics, it works. You don't know why. Nobody should try this.",
            "success": "There's a huge hiss and a ball of steam, and somehow the fire goes out. Your hair doesn't.",
            "mild_success": "The fire goes out, along with the fuse box and half the ceiling paint.",
            "mild_failure": "The burning oil leaps out of the pan in a fireball. The kitchen is on fire.",
            "failure": "A fireball. A big one. The kitchen is on fire and so are the curtains.",
            "critical_failure": "The biggest fireball the street has ever seen. You're the first thing it meets. The cat on the video carries on playing the piano.",
            "checks": {"health": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": -20, "stress": "+M"},
            "failure_sets": {"flags": ["disaster_fire"]},
            "money_lost": {"mild_success": "-M"},
            "deadly": "Threw water on a chip pan",
        },
        {
            "label": "Turn it off and open a window",
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "toaster_grudge",
                        ],
                    },
                    "failure": "From the counter, a small puff of air. Crumbles has blown the curtains into the flame. The kitchen is on fire.",
                    "success": "You turn off the gas and wait it out, while Crumbles watches, disappointed.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "disaster_start_chip_pan",
                            },
                        ],
                    },
                    "success": "You've been here before. Gas off, window open, hands in pockets. It goes out quickly, as if it remembers you.",
                },
            ],
            "description": "Let it calm down on its own.",
            "critical_success": "The flame goes out by itself and the smoke drifts away. The neighbours never knew.",
            "success": "You turn off the gas, step back and wait. It goes out. Phew.",
            "mild_success": "It takes ages to go out and the house smells of chips for a week, but it's out.",
            "mild_failure": "The breeze from the window makes the flame bigger. Much bigger. Fire.",
            "failure": "The curtains blow into the flame. The kitchen is on fire.",
            "critical_failure": "The breeze blows the flame onto the bread bin, the bread bin onto the curtains, the curtains onto everything.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["disaster_fire"]},
        },
        {
            "label": "Order a takeaway and close the kitchen door",
            "description": "Out of sight, out of mind.",
            "critical_success": "When you open the door later, the fire has gone out and left behind one perfect chip. The takeaway was lovely too.",
            "success": "The flame burns itself out. The takeaway is great. You never mention it.",
            "mild_success": "It burns out eventually. The kitchen door is now slightly black.",
            "mild_failure": "When you open the door the kitchen is on fire. The takeaway arrives at the same time.",
            "failure": "Smoke pours under the door halfway through your curry. The fire is spreading.",
            "critical_failure": "The takeaway driver is the one who notices your house is on fire. He doesn't even get a tip.",
            "checks": {"happiness": 1},
            "effects": {"money": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["disaster_fire"]},
        },
    ],
}
