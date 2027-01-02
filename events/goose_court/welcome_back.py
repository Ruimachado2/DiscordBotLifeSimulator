# The Honk of Welcome

EVENT = {
    "id": "goose_court_welcome_back",
    "place": "goose_court",
    "weight": 10,
    "conditions": {"flags": ["return_visit"], "days_away": {"max": 2}},
    "title": "The Honk of Welcome",
    "description": "The chamberlain has your name on a list, in a good way.",
    "options": [
        {
            "label": "Pay your respects",
            "description": "Bow low.",
            "critical_success": "A medal made of crust, pinned by the king.",
            "success": "A dignified nod.",
            "mild_success": "They notice you.",
            "mild_failure": "You bow to a footman.",
            "failure": "Your hat falls off onto royalty.",
            "critical_failure": "You say 'butter' out loud.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Walk the gardens",
            "description": "Stay out of trouble.",
            "critical_success": "A gosling shows you a secret pond.",
            "success": "A lovely stroll.",
            "mild_success": "Mind where you step.",
            "mild_failure": "You step in it.",
            "failure": "A guard follows you all day.",
            "critical_failure": "You wander into the king's bath.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
