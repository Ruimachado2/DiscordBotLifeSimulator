# The Boss From Hell

EVENT = {
    "id": "toxic_boss",
    "min_age": 19,
    "max_age": 70,
    "conditions": {"income": {"min": 1}},
    "title": "The Boss From Hell",
    "description": (
        "Your boss takes credit for your work, emails you at midnight "
        "and just criticised you in front of the whole team for a "
        "mistake they made.\n\n"
        "Your colleagues are watching to see what you do."
    ),
    "options": [
        {
            "label": "Stand up for yourself",
            "description": "Calmly set the record straight.",
            "success": "Your boss backs down and your colleagues quietly cheer.",
            "failure": "Your boss takes it personally and gives you the worst projects for months.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": 8, "stress": -6, "social": 3}
        },
        {
            "label": "Keep your head down",
            "description": "It's just a job. Collect the pay cheque.",
            "success": "You get a bonus for being reliable. The boss leaves you alone.",
            "failure": "The resentment builds up and you dread every Monday.",
            "checks": {"stress": -1},
            "effects": {"money": 6, "stress": -3}
        },
        {
            "label": "Report it to HR",
            "description": "Document everything and make it official.",
            "success": "HR investigates and your boss is moved to another department.",
            "failure": "HR sides with management. Now everyone knows you complained.",
            "checks": {"intelligence": 1},
            "effects": {"stress": -8, "happiness": 4}
        },
        {
            "label": "Quit on the spot",
            "description": "Walk out and don't look back.",
            "success": "The feeling of freedom is incredible. You find a better job within weeks.",
            "failure": "The job market is tough. Your savings drain faster than expected.",
            "conditions": {"money": {"min": 40}},
            "checks": {"money": 1, "social": 1},
            "effects": {"stress": -15, "happiness": 8, "money": -12},
            "sets": {"income": 0},
            "failure_sets": {"income": 0}
        }
    ]
}
