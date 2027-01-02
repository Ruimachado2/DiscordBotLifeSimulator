# A new manager.

EVENT = {
    "id": "work_new_manager_teen",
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
    "title": "Your New Manager Is Nineteen",
    "description": "Your new manager is nineteen, has a lanyard on a lanyard and wants to 'circle back' (talk again) about your whole personality.",
    "options": [
        {
            "label": "Teach them how things work",
            "description": "Gently.",
            "critical_success": "They tell head office you're a genius. Head office believes them.",
            "success": "They listen and the team runs smoothly.",
            "mild_success": "You meet in the middle, somewhere near the kettle.",
            "mild_failure": "They learn one thing: where you keep the good biscuits.",
            "failure": "They nod, then do the opposite in your name.",
            "critical_failure": "They report you for being 'negative and old-fashioned'.",
            "effects": {
                "job_performance": "+M",
                "social": "+S",
            },
            "performance_lost": {
                "critical_failure": "-M",
                "failure": "-S",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Learn their language",
            "description": "Low-key. No cap.",
            "critical_success": "You invent a phrase that everyone in the company starts using.",
            "success": "Fluent. You're their favourite.",
            "mild_success": "You manage one sentence. They're touched.",
            "mild_failure": "They understand you less than before.",
            "failure": "You sound like a stand-in teacher.",
            "critical_failure": "You say it all wrong in a meeting. It's recorded.",
            "effects": {
                "job_performance": "+S",
                "happiness": "+S",
            },
            "performance_lost": {
                "critical_failure": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Wait for them to move on",
            "description": "They usually do.",
            "critical_success": "They leave and recommend you for their bonus.",
            "success": "They leave for a 'journey' within the week.",
            "mild_success": "You keep your head down and it mostly works.",
            "mild_failure": "Still here. Now they have a beanbag.",
            "failure": "They stay, and book a meeting with you every day.",
            "critical_failure": "They're promoted, to your manager's manager, and they remember.",
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "performance_lost": {
                "critical_failure": "-M",
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
    ],
}
