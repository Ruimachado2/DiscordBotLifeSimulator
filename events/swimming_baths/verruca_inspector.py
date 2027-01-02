# The Verruca Inspection

EVENT = {
    "id": "swim_verruca_inspector",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Verruca Inspection",
    "description": "A new rule: every swimmer must show the soles of their feet at the door. The man doing the checking has a torch and takes it very seriously.",
    "options": [
        {
            "label": "Show your feet proudly",
            "description": "You have nothing to hide.",
            "critical_success": "He says they're the finest soles he's ever seen and waives your entry for a year.",
            "success": "Passed with a sticker. You wear it all day.",
            "mild_success": "Passed, after a long, silent second look at your little toe.",
            "mild_failure": "A suspicious mark. It turns out to be a raisin, but not before he calls a colleague.",
            "failure": "You're given a small rubber sock and a look.",
            "critical_failure": "He sounds an alarm. You're walked out through the café in one sock.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Argue about your rights",
            "description": "Feet are private.",
            "critical_success": "You argue so well that the rule is scrapped and strangers buy you crisps.",
            "success": "He concedes the point and switches off his torch.",
            "mild_success": "You're let in with one foot checked. A compromise.",
            "mild_failure": "He has a thick folder of rules. You lose on page six.",
            "failure": "You show your feet anyway, after twenty minutes, with no dignity left.",
            "critical_failure": "You're barred from the pool and the café and, somehow, the car park.",
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "intelligence": "+S",
                "social": "+S",
            },
            "failure_effects": {
                "stress": 20,
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "swim_lifeguard_whistle",
                                "option": "ask_what_rule_it_was",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Word has reached him that you make people check the rule board. He concedes the point and switches off his torch at once.",
                    "failure": "He has heard about you and the rule board, and has read his own all week. You show your feet anyway, after twenty minutes.",
                },
            ],
        },
        {
            "label": "Sneak in behind a family",
            "description": "Walk like a relative.",
            "critical_success": "They're so convinced that they buy you an ice lolly on the way out.",
            "success": "In you go, unexamined and unbothered.",
            "mild_success": "You're in, but must now help carry their inflatable crocodile.",
            "mild_failure": "The youngest announces that you're not theirs.",
            "failure": "Caught. You're checked twice as thoroughly, between the toes.",
            "critical_failure": "You slip on the footbath and the torch follows you all the way down.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "health": "-XS",
                "stress": "+S",
            },
        },
    ],
}
