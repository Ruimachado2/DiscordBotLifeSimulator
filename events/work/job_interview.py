# The Big Interview

EVENT = {
    "id": "job_interview",
    "min_age": 19,
    "max_age": 60,
    "conditions": {"income": {"max": 9}},
    "title": "The Big Interview",
    "description": (
        "You've landed an interview for a job you really want: better "
        "pay, nice office, interesting work. Tomorrow at 9 a.m. you'll "
        "sit across from three senior managers.\n\n"
        "How do you prepare?"
    ),
    "options": [
        {
            "label": "Prepare thoroughly",
            "description": "Research the company and rehearse your answers.",
            "success": "You answer every question perfectly and get the job!",
            "failure": "They ask nothing you prepared for and you stumble through it.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": 3, "stress": 4},
            "failure_effects": {"happiness": -5},
            "sets": {"income": 10}
        },
        {
            "label": "Wing it with charm",
            "description": "People hire people they like.",
            "success": "You have the panel laughing within minutes. The job is yours.",
            "failure": "Your jokes fall flat and they look at you like you're lost.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": 4, "stress": 2},
            "failure_effects": {"happiness": -5, "social": -3},
            "sets": {"income": 9}
        },
        {
            "label": "Exaggerate your CV",
            "description": "Everyone does it, right?",
            "success": "Nobody checks. You get the job, and a bigger title than you expected.",
            "failure": "They ask you to demonstrate a skill you made up. Silence.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": 3, "stress": 6},
            "failure_effects": {"social": -6},
            "sets": {"income": 12}
        },
        {
            "label": "Negotiate a higher salary",
            "description": "Know your worth and ask for it.",
            "success": "They meet your number. You'll earn far more than you hoped!",
            "failure": "They think you're arrogant and offer the job to someone else.",
            "conditions": {"intelligence": {"min": 55}},
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": 5, "stress": 5},
            "failure_effects": {"happiness": -6},
            "sets": {"income": 14}
        }
    ]
}
