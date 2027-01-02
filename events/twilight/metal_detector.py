# The Metal Detector

EVENT = {
    "id": "twilight_metal_detector",
    "stages": [
        "senior",
    ],
    "title": "The Metal Detector",
    "description": "A man at the club is giving up metal detecting because of his knees, and lends you his machine. He says the beach has 'never been properly done'.",
    "options": [
        {
            "label": "Sweep the whole beach",
            "description": "Inch by inch.",
            "critical_success": "A gold coin! The museum pays handsomely and calls you a local hero.",
            "success": "You turn up a ring and a good few coins.",
            "mild_success": "Thirty-seven ring pulls and one pound coin.",
            "mild_failure": "Nothing but a rusty spoon and sore arms.",
            "failure": "The tide comes in while you're wearing the headphones.",
            "critical_failure": "You dig up the pipe that waters the bowling green.",
            "effects": {
                "fitness": "+S",
                "happiness": "+M",
            },
            "failure_effects": {
                "health": "-S",
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+L",
                "success": "+S",
                "mild_success": "+XS",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "standing": {
                "critical_failure": {
                    "council": "-2",
                },
            },
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Find your neighbour's lost ring",
            "description": "They've asked everyone.",
            "critical_success": "You find it in five minutes, and they insist on a reward and a cake.",
            "success": "There it is under the rhubarb. The whole street thinks you're wonderful.",
            "mild_success": "You find an older ring, which raises questions, but they're pleased you tried.",
            "mild_failure": "You find only the rhubarb's label.",
            "failure": "You dig up most of the rhubarb.",
            "critical_failure": "You dig up something they buried on purpose, and they know you've seen it.",
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
                "success": {
                    "neighbours": "+1",
                },
                "failure": {
                    "neighbours": "-1",
                },
                "critical_failure": {
                    "neighbours": "-2",
                },
            },
            "checks": {
                "intelligence": 1,
            },
            "conduct": "kind",
        },
        {
            "label": "Read the manual first",
            "description": "All of it.",
            "critical_success": "On page forty is a secret setting that finds money. It works on the sofa too.",
            "success": "You learn what every beep means and feel very expert.",
            "mild_success": "You understand up to page six.",
            "mild_failure": "The manual is in another language after page two.",
            "failure": "You read all day and the battery leaks in the meantime.",
            "critical_failure": "You press the reset button and it only finds cheese wrappers now, loudly.",
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Give it back",
            "description": "Bad knees might spread.",
            "critical_success": "He's so touched you tried that he gives you his jar of old coins anyway.",
            "success": "He takes it back with a nod and buys you a small beer.",
            "mild_success": "He talks about finds for two hours, pleasantly enough.",
            "mild_failure": "He talks about his knees for three.",
            "failure": "He insists you broke it.",
            "critical_failure": "It goes off in your bag on the bus, the whole way.",
            "effects": {
                "stress": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
