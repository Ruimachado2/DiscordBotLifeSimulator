# The Thursday Night Dilemma

EVENT = {
    "id": "first_party",
    "min_age": 16,
    "max_age": 18,
    "title": "The Thursday Night Dilemma",
    "description": (
        "It's Monday morning. Your friend Alex tells you there's "
        "a huge party on Thursday. Your crush will be there.\n\n"
        "There's just one problem: you have an important "
        "mathematics exam on Friday."
    ),
    "options": [
        {
            "label": "Study all week",
            "description": "Forget the party. Your future matters.",
            "success": "You study hard and ace the mathematics exam!",
            "failure": "You study all week, but the exam is much harder than expected.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {
                "intelligence": 8,
                "happiness": -5,
                "stress": 5
            }
        },
        {
            "label": "Go to the party",
            "description": "You only live once!",
            "success": "You have an amazing night and get closer to your crush!",
            "failure": "The party is disappointing. You barely speak to your crush and regret not studying.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {
                "social": 8,
                "happiness": 8,
                "intelligence": -5,
                "stress": 5
            }
        },
        {
            "label": "Study and go to the party",
            "description": "Try to balance both.",
            "success": "You manage to study and have an amazing time at the party!",
            "failure": "You don't study enough and arrive at the party exhausted.",
            "checks": {"intelligence": 1, "social": 1, "stress": -1},
            "effects": {
                "intelligence": 4,
                "social": 4,
                "happiness": 3
            }
        },
        {
            "label": "Stay home playing games",
            "description": "Exams and romance can wait.",
            "success": "You have a relaxing evening and discover a new favorite game.",
            "failure": "You spend the entire week gaming and feel guilty about ignoring your responsibilities.",
            "checks": {"stress": -1},
            "effects": {
                "happiness": 5,
                "intelligence": -4,
                "stress": -5
            }
        }
    ]
}
