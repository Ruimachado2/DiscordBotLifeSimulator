# An Even Older You Pops Round

EVENT = {
    "id": "time_older_self_visit",
    "stages": ["senior"],
    "weight": 0.6,
    "title": "An Even Older You Pops Round",
    "description": 'There\'s a knock at the door. It\'s you. Older. Much older. Ninety-eight, by the look of it, with a walking stick, a flask of tea and very strong opinions.\n\n"Right," says older-you, walking slowly in. "We need to talk about your knees. And that bucket list."',
    "options": [
        {
            "label": "Ask for advice",
            "description": "Who knows better than you?",
            "critical_success": "Older-you gives you the secret to a long life. It's mostly custard. You feel younger already.",
            "success": "Older-you tells you which doctor to see and which neighbour to avoid. Very useful.",
            "mild_success": "Older-you gives a lot of advice, most of it about bins.",
            "mild_failure": "Older-you can't remember any of it. \"It'll come back to me,\" they say. It doesn't.",
            "failure": "Older-you tells you something terrible about your future knees. You can't stop thinking about it.",
            "critical_failure": "Older-you tells you exactly what you'll die of. You've never been so careful around ducks.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"health": "+M", "intelligence": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["paradox_twins"]},
                    "success": "Older-you has been through the business with two of you and the cereal. 'Check the yoghurt,' they say, then tell you which doctor to see.",
                    "failure": "Older-you says the other one of you turned out fine and you, frankly, didn't. It stays with you.",
                }
            ],
        },
        {
            "label": "Challenge them to a race",
            "description": "Let's see whose knees are worse.",
            "critical_success": "You race round the garden and both cross the line together. You haven't laughed that hard in decades.",
            "success": "You win, narrowly. Older-you says they let you win. They didn't.",
            "mild_success": "Older-you wins with a walking stick. You'll never live it down, and you never will.",
            "mild_failure": "You both pull a muscle at the start and spend the afternoon on the sofa together.",
            "failure": 'You fall over the garden gnome. Older-you says "Ah yes, I remember this."',
            "critical_failure": "Older-you trips you up with the walking stick, on purpose, and wins.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": -20},
        },
        {
            "label": "Do the bucket list together",
            "description": "Two of you. Twice the fun.",
            "critical_success": "You tick off five things in one afternoon, including a hot-air balloon. Older-you says this is the best day they remember.",
            "success": "You both go to the seaside and eat ice cream in the rain. Lovely.",
            "mild_success": 'You manage one thing on the list. It\'s "have a nice cup of tea". Still counts.',
            "mild_failure": "You argue about the list. It turns out older-you added a lot of things.",
            "failure": "The list includes skydiving. You both get as far as the car park before changing your minds.",
            "critical_failure": "Older-you crosses everything off before you get to do any of it.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "mus_donate_junk",
                                "option": "donate_the_spoon",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Older-you insists on seeing the spoon. You both stand in front of it, very moved.",
                }
            ],
        },
        {
            "label": "Send them home",
            "description": "There's only room for one of you in this house.",
            "critical_success": "Older-you understands, leaves their flask as a gift, and it turns out to be the best tea you've ever tasted.",
            "critical_success_sets": {"flags": ["item_flask_of_hindsight"]},
            "success": "Older-you leaves with a wink. You feel oddly comforted.",
            "mild_success": "Older-you leaves, grumbling, and takes the good biscuits.",
            "mild_failure": "Older-you refuses and moves into the spare room. They snore exactly like you.",
            "failure": "Older-you leaves, then calls every day to tell you you're doing it wrong.",
            "critical_failure": "Older-you leaves, but you start turning into them. Your knees click in the same rhythm.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
        },
    ],
}
