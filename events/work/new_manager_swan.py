# A new manager.

EVENT = {
    "id": "work_new_manager_swan",
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {
        "flags": [
            "has_job",
        ],
    },
    "once": True,
    "weight": 0.6,
    "title": "Your New Manager Is a Swan",
    "description": "Head office has appointed a swan. It has the corner office, a firm handshake it can't actually do and very strong views on your filing.",
    "options": [
        {
            "label": "Challenge the swan",
            "description": "You won't be hissed at.",
            "critical_success": "The swan resigns and names you as a reference.",
            "success": "The swan respects strength. You're its deputy.",
            "mild_success": "It backs down a little, and so do you.",
            "mild_failure": "A draw. You're both told off.",
            "failure": "It breaks your stapler and your spirit.",
            "deadly": "Challenged a swan to a fight in the office atrium",
            "critical_failure": "You lose, in front of everyone, in the atrium. It's the sort of losing you don't get up from. The swan asks for your desk to be cleared by four.",
            "effects": {
                "job_performance": "+L",
                "happiness": "+S",
            },
            "performance_lost": {
                "critical_failure": "-L",
                "failure": "-S",
            },
            "failure_effects": {
                "health": -15,
            },
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
        },
        {
            "label": "Bring it bread",
            "description": "Bosses like little gifts.",
            "critical_success": "It gives you a rise for a sourdough.",
            "success": "You're its favourite. Your yearly work review is glowing and damp.",
            "mild_success": "You're tolerated, loaf by loaf.",
            "mild_failure": "It eats the bread and forgets who brought it.",
            "failure": "It takes the bread and the whole sandwich, and does not change its mind about you.",
            "critical_failure": "It was the wrong bread. You're given a written warning, written with a beak.",
            "effects": {
                "money": "-XS",
                "job_performance": "+M",
            },
            "performance_lost": {
                "critical_failure": "-M",
            },
            "money_gained": {
                "critical_success": "+L",
            },
        },
        {
            "label": "File exactly as it likes",
            "description": "Alphabetically, by pond.",
            "critical_success": "Your system is adopted company-wide.",
            "success": "Flawless. It says nothing, which is high praise.",
            "mild_success": "Acceptable to the swan.",
            "mild_failure": "Nearly right. It hisses only twice.",
            "failure": "Wrong pond. Start again.",
            "critical_failure": "You file the swan's lunch.",
            "effects": {
                "job_performance": "+M",
                "stress": "+S",
            },
            "performance_lost": {
                "critical_failure": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
    ],
}
