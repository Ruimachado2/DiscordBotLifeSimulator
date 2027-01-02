# The Inflatable Assault Course

EVENT = {
    "id": "swim_inflatable_session",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Inflatable Assault Course",
    "description": "It's inflatable hour. A giant wobbling obstacle course fills the pool, guarded at the far end by a smiling inflatable octopus.",
    "options": [
        {
            "label": "Go for the record",
            "description": "The board says 41 seconds.",
            "critical_success": "Thirty seconds flat. They wipe the board and write your name in permanent pen.",
            "success": "A new record, by a tiny bit. Glory is yours.",
            "mild_success": "Just short of the record, but you beat the octopus.",
            "mild_failure": "You slide off the first log six times.",
            "failure": "You're stuck in the gap between two inflatables, legs waving.",
            "critical_failure": "You bounce so hard off the octopus that you leave through the skylight. The town sees you pass over the chip shop. The landing is not on anything inflatable.",
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+L",
                "fitness": "+M",
            },
            "failure_effects": {
                "health": -15,
                "happiness": -15,
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "swim_galas_length",
                                "option": "swim_all_forty",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "All those sponsored lengths pay off. A new record, by a tiny bit, and the clipboard woman nods as if she planned it.",
                    "failure": "Your arms are still on the sponsored swim. You're stuck in the gap between two inflatables, legs waving.",
                },
            ],
            "deadly": "Fired through the skylight by an inflatable octopus",
        },
        {
            "label": "Lie on the octopus",
            "description": "And stay there.",
            "critical_success": "The best nap of your life. You wake refreshed, wiser and with a little crown of pond weed on your head.",
            "success": "Bliss. The octopus and you understand each other.",
            "mild_success": "Lovely until a small child lands on you.",
            "mild_failure": "The octopus slowly deflates under you.",
            "failure": "You drift off and wake to the adult lane swim, still aboard.",
            "critical_failure": "You're stuck to the octopus by your bare back, and everyone watches as you peel yourself off.",
            "difficulty": "easy",
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Invite your friend",
            "description": "{friend} has been wanting to.",
            "critical_success": "You and {friend} invent a two-person technique that the staff now teach.",
            "success": "You and {friend} cry laughing for a solid hour.",
            "mild_success": "Great fun, although {friend} uses your head as a stepping stone.",
            "mild_failure": "{friend} shoves you in every time you stand up.",
            "failure": "You and {friend} collide on the top and both get sent out.",
            "critical_failure": "You pop the octopus between you. Neither of you will say who started it.",
            "conditions": {
                "flags": ["best_friend"],
            },
            "effects": {
                "happiness": "+M",
                "social": "+M",
            },
            "failure_effects": {
                "health": "-XS",
                "stress": "+S",
            },
        },
    ],
}
