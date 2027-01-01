# An old friend and an old friend: one more voyage, late in life.

EVENT = {
    "id": "cast_wobbles_last_voyage",
    "title": "One More Voyage",
    "stages": ["senior"],
    "once": True,
    "weight": 2,
    "conditions": {"cast": {"wobbles": {"min": 2}}},
    "description": "{wobbles} has turned the bed into a ship again: blanket sail, walking-stick mast. His whiskers are white and he needs a hand getting aboard.\n\n'I looked after you when you were small,' he says, holding out a paper hat. 'I'm not stopping now you're old. Where to, Admiral?'",
    "options": [
        {
            "label": "The island from your old drawings",
            "description": "Third crayon on the left.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_wobbles_returns",
                                "outcome": "win",
                                "option": "play_the_old_game",
                            },
                        ],
                    },
                    "success": "You've sailed that carpet with him once already, so you know the way. The island is every bit as good.",
                },
            ],
            "critical_success": "You find it, palm tree and purple sun and all. Everyone you ever drew is on the beach, waving. You wake up years younger inside.",
            "success": "You sail all afternoon and land on the island. It's smaller than you remembered and every bit as good.",
            "mild_success": "You sight the island just before your nap, which is near enough.",
            "mild_failure": "Neither of you can remember the way. You row in circles, bickering.",
            "failure": "A sea monster turns out to be the laundry. You get thoroughly tangled.",
            "critical_failure": "The ship goes down with all hands, and you go down with it, onto the floor.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+XL", "stress": "-M"},
            "failure_effects": {"health": -15},
            "sets": {"cast": {"wobbles": "+1"}},
        },
        {
            "label": "Fight one last sea battle",
            "description": "Slippers to the ready.",
            "critical_success": "You sink the whole enemy fleet with two socks and a war cry that rattles the windows. He weeps with pride.",
            "success": "A famous victory. You haven't felt this lively in years.",
            "mild_success": "A draw, on account of both admirals needing a sit down.",
            "mild_failure": "You throw a slipper and your shoulder files a complaint.",
            "failure": "You board the enemy wardrobe and it boards you back.",
            "critical_failure": "You charge across the deck and break the bedside lamp and very nearly yourself.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "fitness": "+S"},
            "failure_effects": {"health": -20},
            "money_lost": {"critical_failure": "-S"},
            "sets": {"cast": {"wobbles": "+1"}},
            "critical_failure_effects": {"health": -30},
        },
        {
            "label": "Drop anchor and swap stories",
            "description": "A quiet harbour will do.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_wobbles_job_interview",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "He tells the one about the job interview, where he sat on the panel. You laugh until the ship rocks.",
                    "failure": "He says you never thanked him properly for that job, and the evening turns heavy.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_wobbles_pay_rise",
                                "option": "promote_him_instead",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "He tells you about his proudest day, the day you promoted him. It's the best company there is.",
                    "failure": "He asks who is looking after the drawer now. You both go quiet, and the evening turns heavy.",
                },
            ],
            "critical_success": "Between you, you remember a whole childhood, down to the smell of the hallway. Nothing you've lost feels quite so lost.",
            "success": "You trade stories until it's dark. It's the best company there is.",
            "mild_success": "He tells the one about the thing under the bed. You drop off halfway, and he doesn't mind.",
            "mild_failure": "You disagree about who was scared of the hoover.",
            "failure": "The old stories make you miss people, and the evening turns heavy.",
            "critical_failure": "You can't remember the name of your old street, and it upsets you both all night.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+L", "intelligence": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"cast": {"wobbles": "+1"}},
        },
        {
            "label": "Say you're staying ashore",
            "description": "The knees have spoken.",
            "critical_success": "'Quite right,' he says, takes his own hat off and puts his feet up beside yours. It is the most peaceful day in years.",
            "success": "He folds the sail without fuss and you do the crossword together instead.",
            "mild_success": "He sails alone to the end of the bed and back, and reports very little.",
            "mild_failure": "He waits in the paper hat, hopefully, for hours.",
            "failure": "He says you're no fun any more, then looks sorry. So do you.",
            "critical_failure": "He sails without you and you lie awake all night worrying whether he can manage the ropes.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "health": "+S"},
            "failure_effects": {"happiness": "-M"},
            "failure_sets": {"cast": {"wobbles": "-1"}},
        },
    ],
}
