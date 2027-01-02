# A pay freeze.

EVENT = {
    "id": "work_pay_freeze",
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {
        "flags": [
            "has_job",
        ],
    },
    "weight": 0.7,
    "title": "The Freeze",
    "description": "An email: pay is frozen 'in these challenging times'. The same email announces a new fountain in reception.",
    "options": [
        {
            "label": "Ask for a rise anyway",
            "description": "If you don't ask, you don't get.",
            "critical_success": "A big rise, paid for by the fountain.",
            "success": "A proper rise. The fountain is scaled down.",
            "mild_success": "A tiny rise, 'not to be mentioned'.",
            "mild_failure": "No, but you get a mug.",
            "failure": "No. And now they know you look at job adverts.",
            "critical_failure": "They explain the freeze, and then somehow your pay goes down.",
            "effects": {
                "happiness": "+M",
                "stress": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "checks": {
                "job_performance": 1,
                "social": 1,
            },
            "sets": {
                "income": "+3",
            },
            "critical_failure_sets": {
                "income": "-2",
            },
            "performance_lost": {
                "failure": "-S",
            },
        },
        {
            "label": "Take home the stationery",
            "description": "Pay yourself in pens.",
            "critical_success": "Nobody misses the good stapler, and you sell it.",
            "success": "A year's supply of everything.",
            "mild_success": "A small pile of sticky notes.",
            "mild_failure": "You get away with one highlighter and a guilty conscience.",
            "failure": "Your bag splits in reception, by the fountain.",
            "critical_failure": "You're caught with a whole chair.",
            "effects": {
                "happiness": "+S",
            },
            "performance_lost": {
                "critical_failure": "-L",
                "failure": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "conduct": "shifty",
        },
        {
            "label": "Do exactly your hours",
            "description": "Not a minute more.",
            "critical_success": "Everyone copies you, and you get more done than ever.",
            "success": "You have found your hobbies again, and sleep.",
            "mild_success": "Evenings return to you.",
            "mild_failure": "You leave on time and feel bad about it.",
            "failure": "Your boss times your tea breaks in revenge.",
            "critical_failure": "You leave mid-sentence, mid-meeting, mid-fire drill.",
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "performance_lost": {
                "critical_failure": "-M",
                "failure": "-S",
            },
        },
    ],
}
