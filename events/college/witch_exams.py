# A student with witch powers sits an exam.

EVENT = {
    "id": "college_witch_exams",
    "title": "The Exam Watcher",
    "description": "Three hours, one exam paper and an invigilator (the person who watches the exam) with squeaky shoes who keeps standing behind you. Your fingers are itching green.",
    "forms": ["human"],
    "weight": 3,
    "conditions": {
        "flags": ["witch_powers", "student"],
    },
    "options": [
        {
            "label": "Frog the exam watcher",
            "key": "frog_the_invigilator",
            "description": "Just for the afternoon.",
            "critical_failure": "The spell bounces off the clock. You finish the exam as a frog.",
            "failure": "You get the clock instead. Nobody knows the time.",
            "mild_failure": "Only their shoes turn into frogs.",
            "mild_success": "A quiet, green three hours. You copy nothing, but you relax.",
            "success": "Total peace. The answers flow.",
            "critical_success": "A top mark, and the invigilator thanks you for the best afternoon of their life.",
            "checks": {
                "intelligence": 1,
            },
            "critical_failure_sets": {
                "form": "frog",
            },
            "effects": {
                "academics": "+L",
            },
            "failure_effects": {
                "academics": "-M",
                "stress": "+M",
            },
        },
        {
            "label": "Do it the honest way",
            "conduct": "honest",
            "description": "Hands under your legs.",
            "critical_failure": "Your chair turns into a toad halfway through.",
            "failure": "You spend an hour not casting anything.",
            "mild_failure": "You answer half of it.",
            "mild_success": "A decent pass.",
            "success": "You did it all yourself and it shows.",
            "critical_success": "The best paper in years, with no magic in it at all.",
            "checks": {
                "academics": 1,
            },
            "effects": {
                "academics": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "critical_failure_effects": {"stress": "=90"},
        },
    ],
}
