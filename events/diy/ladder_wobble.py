# The Top Step

EVENT = {
    "id": "diy_ladder_wobble",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Top Step",
    "description": "A light bulb has gone, the ladder is older than you, and the top step has a sticker saying THIS IS NOT A STEP.",
    "options": [
        {
            "label": "Stand on the top step",
            "description": "It looks like a step.",
            "critical_success": "You balance like a heron, change the bulb and discover you have a gift. The circus leaves you its phone number.",
            "success": "Bulb changed. The sticker was worrying about nothing.",
            "mild_success": "You change it while making a noise like a kettle.",
            "mild_failure": "The ladder walks you across the room.",
            "failure": "The ladder folds and you take the curtain down with you.",
            "critical_failure": "The sticker was right.",
            "key": "top_step",
            "difficulty": "hard",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L", "fitness": "+S"},
            "failure_effects": {"health": -20},
            "money_lost": {"failure": "-S"},
            "deadly": "Stood on the one step that clearly said it was not a step",
        },
        {
            "label": "Fetch something sturdier",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "diy_garage_boot_bench",
                                "option": "carry_it_home",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You stand on the great oak workbench you walked home. It could hold a cow. The new bulb goes in.",
                },
            ],
            "description": "A table, and three cushions.",
            "critical_success": "Your scaffold of furniture is so sound that a passing builder asks to take notes.",
            "success": "Safe, sensible, and you have light again.",
            "mild_success": "The bulb's in, though you've scratched the table.",
            "mild_failure": "You spend an hour building and forget the bulb.",
            "failure": "A chair leg snaps.",
            "critical_failure_effects": {"health": -28},
            "critical_failure": "The whole tower goes, taking the light fitting with it.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Live in the dark",
            "description": "Candles are romantic.",
            "critical_success": "By candlelight you look beautiful. You sleep better than you have in years.",
            "success": "It's cosy, honestly.",
            "mild_success": "Cosy until you step on a plug.",
            "mild_failure": "You eat something by mistake.",
            "failure": "You walk into the door, hard.",
            "critical_failure": "A candle sets a tea towel on fire, and you're buying a new tea towel and a lot more besides.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": -15},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Have Mr Grout hold the ladder",
            "description": "He's very steady with things made of wood.",
            "critical_success": "Not a wobble. While you're up there he sands the light fitting into something a collector would cry over.",
            "success": "He holds it like a rock and talks about pine. Bulb changed.",
            "mild_success": "Bulb in. He won't let go until he's finished his story.",
            "mild_failure": "He lets go to point at a knot in the wood.",
            "failure": "He starts sanding the ladder with you on it.",
            "critical_failure": "He sands clean through a leg.",
            "conditions": {
                "happened": [{"event": "diy_late_sander", "option": "ask_nicely", "outcome": "win"}]
            },
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"health": -15},
        },
    ],
}
