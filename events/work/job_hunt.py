# The Job Centre
# Shows up often for adults with no income.

EVENT = {
    "id": "work_job_hunt",
    "stages": ["young_adult", "adult"],
    "conditions": {"income": {"max": 0}},
    "weight": 3,
    "title": "The Job Centre",
    "description": (
        "The job centre adviser, a man with three pens behind each "
        "ear, slides four leaflets across the desk. \"These are the "
        "only jobs left,\" he whispers. \"Choose wisely.\"\n\n"
        "One of the leaflets is slightly damp."
    ),
    "options": [
        {
            "label": "Office job at Grey Box Ltd",
            "description": "Spreadsheets. Forever. Decent pay.",
            "success": "You're hired! Your desk has a plant, a stapler and a view of a slightly nicer wall.",
            "failure": "You're hired, but only as the person who refills the stapler. The pay is terrible.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+XS", "stress": "+M"},
            "sets": {"income": 10},
            "failure_sets": {"income": 5}
        },
        {
            "label": "Kitchen porter at Burger Baron",
            "description": "Hot, loud, and you can eat the mistakes.",
            "success": "You're the fastest dishwasher Burger Baron has ever seen. Promotion to fryer is mentioned.",
            "failure": "You get the job, but the chips have it in for you.",
            "checks": {"health": 1},
            "effects": {"social": "+S", "stress": "+S", "health": "-XS"},
            "sets": {"income": 7},
            "failure_sets": {"income": 5}
        },
        {
            "label": "Professional queue stander",
            "description": "Stand in queues for rich people.",
            "success": "You have a gift for standing. Celebrities book you weeks in advance.",
            "failure": "You queue for six hours for a man who wanted a different shop.",
            "checks": {"stress": -1},
            "effects": {"stress": "-XS", "happiness": "+XS"},
            "sets": {"income": 6},
            "failure_sets": {"income": 3}
        },
        {
            "label": "The damp leaflet",
            "description": "\"Assistant to a Mysterious Inventor. Excellent pay. Some risk.\"",
            "success": "The inventor is brilliant and pays in gold coins. Your eyebrows are mostly back.",
            "failure": "Your first task is testing the anti-gravity boots. You spend a week on the ceiling.",
            "checks": {"intelligence": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "stress": "+S"},
            "failure_effects": {"health": "-L"},
            "sets": {"income": 13}
        }
    ]
}
