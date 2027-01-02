# The office moves into a lift.

EVENT = {
    "id": "work_office_lift",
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
    "title": "The Office in the Lift",
    "description": "To save money, your whole department now works in the lift. It's still in use.",
    "options": [
        {
            "label": "Claim the corner",
            "description": "There are four.",
            "critical_success": "Your corner is so cosy visitors ride up just to see it.",
            "success": "The best corner. A plant is installed.",
            "mild_success": "A decent corner with most of a desk.",
            "mild_failure": "A corner, shared with a man from accounts.",
            "failure": "You get the corner with the buttons and press them all day.",
            "deadly": "Flattened in the lift by a delivery of rolled carpet",
            "critical_failure": "The doors open and a delivery of carpet falls in on you, roll after roll. By home time you are very flat, and the lift takes you down to the lobby and back all night.",
            "effects": {
                "happiness": "+S",
                "job_performance": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Complain formally",
            "description": "There are rules.",
            "critical_success": "You get the boss's office. The boss gets the lift.",
            "success": "You get a real room with a real window.",
            "mild_success": "You're moved to the stairs.",
            "mild_failure": "They agree to lower the music.",
            "failure": "Your complaint is filed in the old office, which is now a lift shaft.",
            "critical_failure": "The form has to be handed in on a floor the lift now skips.",
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "checks": {
                "intelligence": 1,
            },
            "performance_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Make it a feature",
            "description": "Lift meetings only.",
            "critical_success": "A business magazine calls it visionary.",
            "success": "Everyone gets much more done, floor by floor.",
            "mild_success": "Meetings have never been so brief.",
            "mild_failure": "Short meetings, but they make you feel sick.",
            "failure": "Nobody can hear you over 'doors closing'.",
            "critical_failure": "The lift sticks during your meeting, for five hours.",
            "effects": {
                "job_performance": "+M",
            },
            "performance_lost": {
                "critical_failure": "-M",
                "failure": "-S",
            },
            "checks": {
                "social": 1,
            },
        },
    ],
}
