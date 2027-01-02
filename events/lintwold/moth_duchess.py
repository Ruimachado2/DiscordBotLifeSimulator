# The ruler of Lintwold. Win her over and she draws a map to the way
# out (lintwold_map, used in way_out.py).

EVENT = {
    "id": "lintwold_moth_duchess",
    "title": "The Moth Duchess",
    "place": "lintwold",
    "conditions": {"flags": ["-lintwold_map"]},
    "description": (
        "Two moth guards in cardigan armour escort you to a throne made "
        "of a single enormous winter coat. On it sits the Moth Duchess, "
        "wings like old velvet curtains. She is eating a scarf. 'A visitor,' "
        "she says. 'How rare. How woollen.'"
    ),
    "options": [
        {
            "label": "Kneel and compliment her wings",
            "description": "Flattery works on most royalty.",
            "critical_success": "The Duchess is so charmed she draws you a map to the way out on a sock, and gives you her second-best scarf to keep warm.",
            "success": "She flutters with pleasure and sketches the way out on an old sock. 'When the light comes,' she says, 'follow this.'",
            "mild_success": "She looks very pleased with herself and hands you a sock with a few lines on it. It might be a map. It might be a doodle. You'll keep it.",
            "mild_failure": "You compliment her antennae instead. She's sensitive about her antennae. You're dismissed.",
            "failure": "You kneel on her favourite mitten. She has you thrown out of the throne coat by its sleeves.",
            "critical_failure": "You sneeze on her wings. Dust everywhere. The guards chase you halfway across Lintwold with knitting needles.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["lintwold_map"]},
        },
        {
            "label": "Offer her your jumper",
            "description": "It's the only thing you have that she'd want to eat.",
            "critical_success": "She eats it slowly, with her eyes closed. 'Cashmere,' she whispers. She draws you a map home and knights you with a knitting needle.",
            "success": "She happily eats the whole jumper and draws you a map to the way out in return. You're a bit cold, but hopeful.",
            "mild_success": "She nibbles a sleeve and gives you a rough map in exchange. You keep the rest of the jumper. It's a vest now.",
            "mild_failure": "She sniffs it. 'Acrylic.' She hands it back with a look of deep disappointment. No map.",
            "failure": "She eats the jumper, says thank you, and gives you nothing. Moths are like that. You're cold now too.",
            "critical_failure": "She eats the jumper, your socks and one shoelace before the guards can stop her. You leave shivering and mapless.",
            "checks": {"happiness": 1},
            "money_lost": {"critical_failure": "-XS", "failure": "-XS"},
            "effects": {"social": "+S", "happiness": "+M"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
            "sets": {"flags": ["lintwold_map"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "lintwold_button_market",
                                "option": "pinch_a_shiny_button",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "She happily eats the jumper, says she has heard about you and a certain button at the market, laughs like a rustling curtain and draws you the way out anyway.",
                    "failure": "She eats the jumper, says she has heard about you and that button, and gives you nothing.",
                }
            ],
        },
        {
            "label": "Demand to be sent home",
            "description": "You're a free citizen of somewhere else. Probably.",
            "critical_success": "Your boldness amuses her. She laughs a dusty laugh and has a map drawn for you at once. 'The light comes when it comes.'",
            "success": "She sighs and draws you a map. 'It won't open before it's ready,' she warns. 'Nothing here does.'",
            "mild_success": "She quickly writes a few directions on a hankie, though she'd rather not. Better than nothing.",
            "mild_failure": "'The way out opens when it opens,' she says, and goes back to eating her scarf.",
            "failure": "She gets upset and makes you sort her sock drawer as a punishment. It takes all day. None of them match.",
            "critical_failure": "She orders you thrown into the Moth Pit. It's just a pit full of moths, but it's a long night.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": 20},
            "sets": {"flags": ["lintwold_map"]},
            "difficulty": "hard",
        },
    ],
}
