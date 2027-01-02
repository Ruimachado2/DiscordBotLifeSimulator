# A zombie at work never takes a break.

EVENT = {
    "id": "zombie_no_lunch",
    "title": "Employee of the Month",
    "description": "Your boss has noticed. No lunch, no tea breaks, no going home with a cold. There's a certificate, and talk of everyone else being more like you.",
    "forms": ["zombie"],
    "weight": 3,
    "conditions": {
        "flags": ["has_job"],
    },
    "options": [
        {
            "label": "Accept the certificate",
            "description": "You've earned it. Even after death.",
            "critical_failure": "Your hand comes off in the handshake, with the certificate in it.",
            "failure": "Your colleagues hide your chair and your left shoe.",
            "mild_failure": "They're cross, and the certificate has your name wrong.",
            "mild_success": "A polite round of applause and a small bonus.",
            "success": "A bonus, a frame and the good desk by the window.",
            "critical_success": "They name the meeting room after you.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "money": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "social": "-M",
            },
        },
        {
            "label": "Demand back pay for every lunch",
            "conduct": "selfish",
            "description": "It adds up.",
            "critical_failure": "Your boss takes money from your pay for the carpet.",
            "failure": "They send you home for the first time ever.",
            "mild_failure": "You're given a sandwich instead.",
            "mild_success": "You get a little extra.",
            "success": "They work it out and pay up, looking pained.",
            "critical_success": "The sum is so large that they pay it just to stop you standing there.",
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "performance_lost": {
                "critical_failure": "-M",
                "failure": "-S",
            },
            "effects": {
                "money": "+L",
            },
            "failure_effects": {
                "stress": 20,
            },
        },
    ],
}
