# A Torch Under the Chin

EVENT = {
    "id": "camp_torch_under_chin",
    "stages": ["teen", "young_adult", "adult"],
    "title": "A Torch Under the Chin",
    "description": "Round the fire it's your turn for a ghost story. Everyone has toasted something and looks ready to be frightened.",
    "options": [
        {
            "label": "Tell the one about the zip",
            "description": "Every camper's nightmare.",
            "critical_success": "Grown men weep. Nobody dares sleep, and you're asked back every year for ever.",
            "success": "A perfect shiver goes round the fire. Somebody drops a marshmallow.",
            "mild_success": "They jump once, at the bit where the log pops.",
            "mild_failure": "You forget the ending and say 'and then it was fine'.",
            "failure": "Someone has heard it and tells the ending first, better.",
            "critical_failure": "A real zip goes off behind you and you scream loudest of all, into the marshmallows.",
            "checks": {
                "social": 1,
                "intelligence": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_sets": {
                "flags": ["mood_humiliated"],
            },
        },
        {
            "label": "Make it up as you go",
            "description": "Start with a lighthouse and see.",
            "critical_success": "The story is so good that a man from a publisher, camping in a onesie, pays you for it on the spot.",
            "success": "Somehow the lighthouse, the dentist and the ham all tie together. Applause.",
            "mild_success": "The middle sags, but the ham saves it.",
            "mild_failure": "You're twenty minutes in and there's still no ghost.",
            "failure": "Half of them go to bed. The other half are already asleep.",
            "critical_failure": "You accidentally describe the warden in detail, and he's standing right there.",
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+M",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "conditions": {
                "personality": {
                    "curious": {
                        "min": 1,
                    },
                },
            },
        },
        {
            "label": "Just toast marshmallows",
            "description": "Let someone else do the talking.",
            "critical_success": "You produce the first perfect marshmallow in recorded history. People queue to see it.",
            "success": "Golden outside, gooey inside. Story enough.",
            "mild_success": "A bit burnt, which you claim to prefer.",
            "mild_failure": "It falls in the fire, and so does the next one.",
            "failure": "You wave a flaming one about and singe your fringe.",
            "critical_failure": "Molten sugar, bare knee. The scream is better than any story told that night.",
            "difficulty": "easy",
            "effects": {
                "happiness": "+S",
                "stress": "-XS",
            },
            "failure_effects": {
                "health": "-XS",
            },
            "critical_failure_effects": {"health": -20},
        },
        {
            "label": "Tell the one about Norman",
            "description": "Every word of it happened.",
            "critical_success": "At the pension allowances a grown man screams. It's the finest ghost story the field has heard.",
            "success": "The accountant who won't stop talking goes down a storm. Nobody wants the spirit board.",
            "mild_success": "They like the glass sliding about. The tax part loses them.",
            "mild_failure": "You do the pension allowances in full. Two campers leave.",
            "failure": "Somebody says their uncle was Norman and they won't have him mocked.",
            "critical_failure": "The torch dies and a dry voice behind you asks for your receipts. You scream loudest.",
            "conditions": {
                "happened": [
                    {
                        "event": "friend_haunted_sleepover",
                        "option": "let_norman_talk",
                        "outcome": "win",
                    },
                ],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+M",
            },
            "failure_sets": {
                "flags": ["mood_humiliated"],
            },
        },
    ],
}
