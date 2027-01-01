# The Pavement Is a Rink

EVENT = {
    "id": "wx_black_ice",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Pavement Is a Rink",
    "description": "Overnight, whatever the calendar says, the whole street has frozen into one sheet of ice. An old gentleman is already going past sideways, raising his hat as he goes.",
    "options": [
        {
            "label": "Glide with style",
            "description": "Lean into it.",
            "critical_success": "You skate the length of the street in one go, pirouette and receive scores from every window.",
            "success": "An elegant journey. You arrive early and exhilarated.",
            "mild_success": "You arrive, mostly upright, waving your arms like a windmill.",
            "mild_failure": "You make a long, slow tour of other people's gates.",
            "failure": "You land on your backside, twice in the same place.",
            "critical_failure": "You go the whole hill on your front, at enormous speed, over the harbour wall and through the ice. Everyone agrees it was very stylish.",
            "deadly": "Glided with great style down an icy hill into the harbour",
            "checks": {
                "fitness": 1,
                "health": 1,
            },
            "difficulty": "hard",
            "effects": {
                "fitness": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "health": -25,
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Put socks over your shoes",
            "description": "An old trick.",
            "critical_success": "It works so well that you start a craze, and sell your spare socks at the corner.",
            "success": "Grip like a gecko.",
            "mild_success": "One sock stays on.",
            "mild_failure": "The socks freeze to the pavement, with you in them.",
            "failure": "You fall over while putting the second one on.",
            "critical_failure": "The socks were your best ones, and a dog takes both, with a shoe.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -15,
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "super_sock_thief",
                                "option": "leave_a_thank_you_note",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The sock collector's neatly sorted pile is just the thing. Grip like a gecko.",
                    "failure": "You fall over hunting for a matching one, which the collector would have wanted.",
                },
            ],
        },
        {
            "label": "Grit the whole street yourself",
            "description": "Someone has to.",
            "critical_success": "The close names a bin after you. A very good bin.",
            "success": "Pensioners bring you tea and you're thought very well of.",
            "mild_success": "You grit half and run out.",
            "mild_failure": "You were using sugar.",
            "failure": "You put your back out.",
            "critical_failure": "You were using the plaster of Paris. The postman is still there.",
            "critical_failure_effects": {"social": -20},
            "checks": {
                "health": 1,
            },
            "effects": {
                "social": "+M",
                "fitness": "+S",
            },
            "failure_effects": {
                "health": -20,
                "stress": "+S",
            },
            "sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wx_black_ice",
                                "option": "grit_the_whole_street_yourself",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The street remembers last time and has the kettle on before you start.",
                    "failure": "They're all watching from their windows, expecting great things. You put your back out.",
                },
            ],
        },
    ],
}
