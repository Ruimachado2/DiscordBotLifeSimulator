# Surprise!

EVENT = {
    "id": "rel_surprise_twins",
    "stages": ["young_adult", "adult"],
    "max_age": 45,
    "conditions": {"partner": ["dating", "married"], "children": {"max": 3}},
    "weight": 0.25,
    "sets": {"children": "+2"},
    "title": "Surprise!",
    "description": (
        "Your partner sits you down. They have news. They have a scan. "
        "The scan has two little blobs on it.\n\n"
        "Twins. You're having twins. Whether you planned it or not, two "
        "tiny people are on their way."
    ),
    "options": [
        {
            "label": "Panic-buy everything",
            "description": "Two of everything. Immediately.",
            "success": "By the time the twins arrive, the house is a fortress of nappies and tiny socks. You are ready for anything.",
            "failure": "You buy two of everything, including two prams, which don't fit through the door. Or in the house at all.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-M", "stress": "-S", "happiness": "+M"}
        },
        {
            "label": "Read every parenting book",
            "description": "Knowledge is power.",
            "success": "You become an expert. Other parents ask you for advice. The twins sleep through the night by week three.",
            "failure": "Every book says something different. You end up with a schedule written by twelve authors that nobody follows.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"}
        },
        {
            "label": "Call in the grandparents",
            "description": "Many hands make light work.",
            "success": "The grandparents move in for a month and it's wonderful. You sleep. You even shower.",
            "failure": "The grandparents move in for a month and reorganise everything. You can't find a single spoon.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "social": "+S"}
        },
        {
            "label": "Embrace the chaos",
            "description": "Two babies. How bad can it be?",
            "success": "It's chaotic, loud and sticky, and you've never laughed so much. The twins are a comedy double act from day one.",
            "failure": "Very bad, it turns out. You haven't slept since. You have forgotten what the sky looks like.",
            "checks": {"happiness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+L", "health": "-S"}
        }
    ]
}
