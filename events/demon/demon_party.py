# Pib, the mischievous demon (data/demon.py), throws a party.

EVENT = {
    "id": "demon_party",
    "title": "Pib Is Having People Over",
    "description": (
        "You come home to music, flashing lights and about forty small demons in party "
        "hats. Pib is on the kitchen table, doing the limbo under a lit candle. 'You're "
        "back!' he shouts. 'We've had a lovely time. You're out of crisps.'"
    ),
    "conditions": {"flags": ["demon_haunting"]},
    "options": [
        {
            "label": "Join the party",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "demon_bargain",
                            }
                        ],
                    },
                    "success": "Half the guests have read your contract and want your autograph. You dance till dawn.",
                    "failure": "The demons eat everything, including the fridge, and leave a contract where it was.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_uncle_dance",
                                "option": "accept_the_challenge",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You do what you did to that uncle. You dance with demons until dawn, and they can't keep up.",
                },
            ],
            "description": "If you can't beat them...",
            "critical_success": "Best party of your life. You win the limbo, the demons carry you round the garden, and they tidy up before they leave.",
            "success": "You dance with demons until dawn. It's surprisingly wholesome.",
            "mild_success": "You have a nice time, though one demon keeps calling you 'Steve'.",
            "mild_failure": "The party goes on for three days. You need a week to recover.",
            "failure": "The demons eat everything, including the fridge.",
            "critical_failure": "The neighbours complain, the police come, and only you get the fine.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -20, "money": "-M"},
            "standing": {"critical_failure": {"neighbours": "-2"}},
        },
        {
            "label": "Turn the music off and the lights on",
            "description": "The universal end of every party.",
            "critical_success": "The lights come on and the demons scatter like teenagers. Pib, very embarrassed at being seen in a party hat, leaves with them.",
            "success": "Lights on, music off. The party's over, and Pib goes off in a sulk to find a better house.",
            "mild_success": "Everyone groans and leaves, Pib last, dragging his feet. He's gone.",
            "mild_failure": "They turn the music back on. They have more remotes than you.",
            "failure": "They're demons. They like the dark less than you'd think, but they like your sofa more.",
            "critical_failure": "You switch on the lights and the bulb pops. Forty pairs of glowing eyes turn to you.",
            "checks": {"stress": -1, "social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-demon_haunting", "banished_pib"]},
        },
        {
            "label": "Charge them entry",
            "conduct": "selfish",
            "description": "It's your house. Five pounds a demon.",
            "critical_success": "Forty demons, five pounds each, plus a cloakroom fee. You've never been richer. They want to come back next week.",
            "success": "They pay up, grumbling. You make a tidy profit.",
            "mild_success": "Half of them pay. The other half pay in buttons.",
            "mild_failure": "They pay you in demon money. It's hot to the touch and smells of eggs.",
            "failure": "They start a demon union and charge YOU entry.",
            "critical_failure": "They all leave without paying and take your kettle.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+M", "money": "-S"},
        },
        {
            "label": "Go to bed with earplugs",
            "description": "It's their party. It's your bed.",
            "critical_success": "You sleep perfectly. In the morning the house is cleaner than you left it, and there's a thank-you card.",
            "success": "The earplugs work. You sleep. They let you.",
            "mild_success": "You get a few hours. Someone tucks you in. You don't ask who.",
            "mild_failure": "The bass comes up through the mattress. No sleep.",
            "failure": "The party moves into your bedroom.",
            "critical_failure": "You wake up in the middle of the party, on the table, in a party hat.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "health": "+S"},
            "failure_effects": {"health": "-S", "stress": "+M"},
        },
    ],
}
