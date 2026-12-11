# The University Decision

EVENT = {
    "id": "university",
    "stages": ["young_adult"],
    "title": "The University Decision",
    "description": (
        "You've finished high school. Your future is uncertain. "
        "It's time to decide what comes next."
    ),
    "options": [
        {
            "label": "Go to university",
            "description": "Invest in your education.",
            "success": "You get accepted into your preferred university!",
            "failure": "You struggle with the admission process and feel uncertain.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+L", "money": "-S", "stress": "+S"}
        },
        {
            "label": "Get a full-time job",
            "description": "Start earning money immediately.",
            "success": "You find a great job with opportunities for growth.",
            "failure": "You struggle to find a job you actually enjoy.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "intelligence": "-XS"},
            "sets": {"income": 7},
            "failure_sets": {"income": 4}
        },
        {
            "label": "Travel for a year",
            "description": "Explore the world before settling down.",
            "success": "You meet incredible people and discover new perspectives.",
            "failure": "You spend more money than expected and have to return early.",
            "conditions": {"money": {"min": 30}},
            "checks": {"money": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+M", "money": "-M"}
        },
        {
            "label": "Take a year off",
            "description": "Figure out what you really want.",
            "success": "You discover a passion that changes your plans.",
            "failure": "You spend most of the year feeling directionless.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "intelligence": "+XS"}
        }
    ]
}
