# Finals Week

EVENT = {
    "id": "finals_week",
    "min_age": 18,
    "max_age": 24,
    "title": "Finals Week",
    "description": (
        "Three exams in two days. You've been to about half the "
        "lectures, the library is packed, and the coffee machine is "
        "broken.\n\n"
        "How do you survive?"
    ),
    "options": [
        {
            "label": "Pull all-nighters",
            "description": "Sleep is for after the exams.",
            "success": "Fuelled by energy drinks, you somehow ace all three.",
            "failure": "You fall asleep in the middle of your second exam.",
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"intelligence": 10, "health": -6, "stress": 8}
        },
        {
            "label": "Make a study schedule",
            "description": "Plan every hour and stick to it.",
            "success": "Your schedule works perfectly. You walk into each exam calm and ready.",
            "failure": "You spend so long colour-coding the schedule that there's no time left to study.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": 7, "stress": 2}
        },
        {
            "label": "Join a study group",
            "description": "Divide the material and teach each other.",
            "success": "Explaining topics to others makes everything click.",
            "failure": "Half the group didn't do their part. You're all equally lost.",
            "conditions": {"social": {"min": 35}},
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"intelligence": 6, "social": 5}
        },
        {
            "label": "Drop the hardest class",
            "description": "Cut your losses.",
            "success": "With one exam gone, you do well in the other two.",
            "failure": "You lose your fees for the class and still struggle with the rest.",
            "checks": {"stress": -1},
            "effects": {"stress": -10, "intelligence": -3, "money": -4}
        }
    ]
}
