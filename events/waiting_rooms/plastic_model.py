# The Model on the Desk

EVENT = {
    "id": "wait_anatomy_model",
    "title": "The Model on the Desk",
    "description": "On the doctor's desk is a plastic model of a body with parts you can take out. The doctor has been called away, and the liver is just sitting there, loose.",
    "options": [
        {
            "label": "Put it back together",
            "description": "Properly this time.",
            "critical_success": "You do it so well that the returning doctor pays you to fix the other two.",
            "success": "Every part is back in place. The doctor is impressed.",
            "mild_success": "There's one piece left over, but it looks fine.",
            "mild_failure": "The lungs won't go in.",
            "failure": "The whole thing bursts apart.",
            "critical_failure": "The doctor walks in as you're holding the heart and asks for your full name, to put on the bill for a lost clip.",
            "effects": {
                "intelligence": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Do not touch it",
            "description": "Sit on your hands.",
            "critical_success": "The doctor says you're the first patient in years to resist, and refunds your form fee.",
            "success": "You show amazing self-control.",
            "mild_success": "You only nudge it with your knee.",
            "mild_failure": "It falls apart on its own and you look guilty.",
            "failure": "You sneeze and the kidneys go everywhere.",
            "critical_failure": "You sit on your hands so long that you can't shake hands, and then you knock it over.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "checks": {
                "stress": -1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Study it for self-diagnosis",
            "description": "Find where it hurts.",
            "critical_success": "You correctly identify the problem, the doctor agrees and you're cured before the kettle boils.",
            "success": "You learn where your spleen is and feel much better.",
            "mild_success": "You find that your pain is somewhere between two of the parts.",
            "mild_failure": "You're convinced you have two of something.",
            "failure": "You're sure it's fatal and have a little cry.",
            "critical_failure": "You argue with the doctor about where the liver goes and get sent to the back.",
            "effects": {
                "health": "+S",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+L",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Pocket the liver",
            "description": "A souvenir. Why?",
            "critical_success": "No one ever misses it, and a collector of odd livers pays well.",
            "success": "It sits on your shelf, and visitors always ask about it.",
            "mild_success": "It rattles in your pocket all day.",
            "mild_failure": "You're stopped at the door and hand it back.",
            "failure": "It drops out at the reception desk.",
            "critical_failure": "You're banned from the surgery and billed for a whole new torso.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": 20,
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {"critical_failure": -200},
            "conduct": "shifty",
            "difficulty": "hard",
            "critical_failure_effects": {"social": -20},
        },
    ],
}
