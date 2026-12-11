# Your First Summer Job

EVENT = {
    "id": "summer_job",
    "stages": ["teen", "young_adult"],
    "title": "Your First Summer Job",
    "description": (
        "Summer is approaching. Your parents suggest getting a "
        "summer job to earn some money. You have several options."
    ),
    "options": [
        {
            "label": "Work at a restaurant",
            "description": "A busy job, but decent money.",
            "success": "Your hard work impresses the manager. You earn good money!",
            "failure": "The job is exhausting and your manager is difficult.",
            "checks": {"social": 1, "health": 1},
            "effects": {"money": "+M", "social": "+XS", "stress": "+S"}
        },
        {
            "label": "Work at a supermarket",
            "description": "A stable and predictable job.",
            "success": "You become a reliable employee and save some money.",
            "failure": "The long shifts leave you exhausted.",
            "checks": {"health": 1},
            "difficulty": "easy",
            "effects": {"money": "+S", "stress": "+XS"}
        },
        {
            "label": "Start a small business",
            "description": "Take a risk and try something yourself.",
            "success": "Your little business becomes surprisingly popular!",
            "failure": "You lose some of your savings trying to make it work.",
            "conditions": {"money": {"min": 20}},
            "checks": {"intelligence": 1, "money": 1},
            "difficulty": "hard",
            "effects": {"money": "+L", "intelligence": "+S", "stress": "+M"},
            "failure_effects": {"money": "-M", "stress": "+S"}
        },
        {
            "label": "Enjoy your summer",
            "description": "Forget working. It's time to relax.",
            "success": "You have the summer of your life!",
            "failure": "Summer flies by and you regret not earning anything.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "money": "-XS"}
        }
    ]
}
