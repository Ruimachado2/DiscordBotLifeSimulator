# Regular Customer

EVENT = {
    "id": "galactic_welcome_back",
    "place": "galactic_services",
    "weight": 10,
    "conditions": {"flags": ["return_visit"], "days_away": {"max": 2}},
    "title": "Regular Customer",
    "description": "Kevin at information waves. You have a loyalty card now.",
    "options": [
        {
            "label": "Spend your points",
            "description": "Treat yourself.",
            "critical_success": "Points trebled and a free plush Pump-Pump.",
            "success": "You get a nice pile of prizes.",
            "mild_success": "A keyring.",
            "mild_failure": "The points have expired.",
            "failure": "The till rejects you.",
            "critical_failure": "Your card sets off the tannoy, which reads your balance aloud.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Chat to the night staff",
            "description": "Old friends.",
            "critical_success": "They let you ride the floor polisher.",
            "success": "A nice cup of something.",
            "mild_success": "Brief but kind.",
            "mild_failure": "They're busy counting the stock.",
            "failure": "You are handed a mop.",
            "critical_failure": "Your name is put on the staff work timetable by mistake.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
