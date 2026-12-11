# Running on Empty

EVENT = {
    "id": "burnout",
    "conditions": {"stress": {"min": 80}},
    "weight": 4,
    "title": "Running on Empty",
    "description": (
        "You can't remember the last time you had a proper night's "
        "sleep. Your hands shake, your head pounds, and you snapped "
        "at someone who didn't deserve it.\n\n"
        "Your body is telling you something."
    ),
    "options": [
        {
            "label": "Take a real break",
            "description": "Cancel everything for a week.",
            "success": "You rest properly for the first time in ages and come back recharged.",
            "failure": "You can't stop worrying about everything you're missing.",
            "checks": {"money": 1, "happiness": 1},
            "effects": {"stress": "-XXL", "happiness": "+M", "money": "-XS"}
        },
        {
            "label": "Exercise it out",
            "description": "Go for runs and hit the gym.",
            "success": "Moving your body clears your head. You sleep better.",
            "failure": "You push too hard and end up sore and injured.",
            "checks": {"health": 1},
            "effects": {"stress": "-L", "health": "+M"}
        },
        {
            "label": "Spend time with friends",
            "description": "Laugh, talk, forget about it for a while.",
            "success": "A night of laughing with friends reminds you what matters.",
            "failure": "You're too drained to enjoy it and leave early.",
            "conditions": {"social": {"min": 30}},
            "checks": {"social": 1},
            "effects": {"stress": "-L", "happiness": "+M", "social": "+S"}
        },
        {
            "label": "Power through",
            "description": "Coffee and willpower. It'll be fine.",
            "success": "Somehow, you make it through the crunch.",
            "failure": "You collapse from exhaustion and end up seeing a doctor.",
            "checks": {"health": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "+S", "intelligence": "+XS", "health": "-M", "stress": "+S"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Worked themselves to death. Their boss sent a fruit basket"
        }
    ]
}
