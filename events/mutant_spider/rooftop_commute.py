# The Rooftop Commute
# Why take the bus when you can swing?

EVENT = {
    "id": "spider_rooftop_commute",
    "conditions": {"flags": ["has_job", "spider_powers"]},
    "stages": ["young_adult", "adult"],
    "title": "The Rooftop Commute",
    "description": (
        "The buses are on strike again. The trains have 'leaves on the "
        "line'. You're going to be late and your boss has already sent "
        "you a single, chilling full stop by text.\n\n"
        "From your window you can see a long, inviting line of rooftops "
        "all the way into town."
    ),
    "options": [
        {
            "label": "Swing to work",
            "description": "Web, swing, repeat. What could go wrong?",
            "critical_success": "You swing into town in four minutes flat, land neatly at your desk and even pick up a coffee on the way. You will never ride a bus again.",
            "success": "A breathtaking swing across the town. You arrive early, windswept and very pleased with yourself.",
            "mild_success": "You arrive on time but with a pigeon feather in your teeth and one shoe. Nobody mentions the shoe.",
            "mild_failure": "You swing straight through a chip-shop sign and land in a skip. You arrive late, bruised and smelling of vinegar.",
            "failure": "Your web lets go above the high street. You land on a bus shelter, then through it.",
            "critical_failure": "You swing into the side of a double-decker on diversion. The driver is fine. You are a bus-shaped mess on the pavement.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M", "health": "-S"},
            "failure_effects": {"health": -30},
            "deadly": "Web-swung into the side of a double-decker that was advertising travel insurance",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_nans_costume"]},
                    "success": "Nan's knitted suit flaps heroically as you swing across town. You arrive early, windswept and very warm.",
                    "failure": "A stitch of nan's suit catches on an aerial. Your web lets go and you unravel onto a bus shelter.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "dare_high_street_parkour",
                                "option": "leap_the_roof_gap",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You already know these roofs, now with silk. You arrive early and very pleased with yourself.",
                    "failure": "You know the way, over the chip shop bins. Your web lets go in much the same place.",
                },
            ],
        },
        {
            "label": "Walk the whole way",
            "description": "Slow, honest and very sweaty.",
            "critical_success": "You walk in, find a tenner on the way and arrive just as your boss announces everyone's going home early.",
            "success": "A nice brisk walk. You're late, but so is everyone else.",
            "mild_success": "You get in late and your boss sighs, but you feel healthier than you have in weeks.",
            "mild_failure": "You get lost following a shortcut and end up at a goat farm. The goats are friendly. Your boss is not.",
            "failure": "You arrive two hours late, drenched, to find a meeting about punctuality.",
            "critical_failure": "You walk into the wrong office, sit at the wrong desk and work there all day. Your real boss reports you missing.",
            "performance_lost": {"critical_failure": "-M", "failure": "-S", "mild_failure": "-XS"},
            "checks": {"health": 1},
            "difficulty": "easy",
            "effects": {"health": "+S", "stress": "-XS"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": 10},
        },
        {
            "label": "Phone in sick",
            "description": "Cough twice. Sound tragic.",
            "critical_success": "Your boss is so sorry for you he sends a get-well hamper. You spend the day in bed eating cheese.",
            "success": "A lovely day off. You catch up on sleep and the telly.",
            "mild_success": "You get the day off, but your boss asks for a doctor's note in a very suspicious voice.",
            "mild_failure": "You do your cough, then sneeze a little web down the phone. There is a long pause.",
            "failure": "Your boss spots your photo on the local news, dangling from the clock tower 'for fun'. You're on a warning.",
            "critical_failure": "You phone in sick, then bump into your boss in the park while web-swinging. He doesn't even look angry. He just looks tired.",
            "performance_lost": {"critical_failure": "-M", "failure": "-S"},
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"money": "-S", "stress": "+M"},
        },
        {
            "label": "Hitch a ride on a lorry roof",
            "description": "Stick on. Hold on. Hope it is going your way.",
            "critical_success": "The lorry drops you outside your office. The driver hoots, waves and gives you a sandwich out of the window.",
            "success": "A breezy ride into town on top of a delivery lorry. You hop off at the lights. Brilliant.",
            "mild_success": "The lorry gets you to town, but it's full of onions. You smell like soup all day.",
            "mild_failure": "The lorry turns onto the motorway. You arrive in a different county and get a train back.",
            "failure": "The lorry goes under a low bridge. You do not. You wake up in a hedge.",
            "critical_failure": "The lorry is going to the coast. You spend a night on a ferry and arrive in another country with no passport and very sticky hands.",
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+M"},
            "failure_effects": {"health": -25, "stress": "+S"},
            "deadly": "Rode the roof of a lorry under a bridge marked 'Low Bridge' in very large letters",
            "money_lost": {"mild_failure": "-XS"},
        },
    ],
}
