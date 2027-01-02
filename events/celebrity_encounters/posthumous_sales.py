# A declared-dead rock star sells well.

EVENT = {
    "id": "celeb_posthumous_sales",
    "title": "Better Than Ever",
    "description": "Your record company rings, very happy. Since you were officially declared dead, your records have been selling better than ever. They'd be grateful if you didn't spoil it.",
    "weight": 3,
    "conditions": {
        "flags": ["signed_rockstar"],
        "experiences": ["declared_dead"],
        # Not once the fans have seen them alive.
        "not_happened": [
            {
                "event": "celeb_posthumous_sales",
                "option": "make_a_miraculous_return",
                "outcome": ["win", "mild_failure", "failure"],
            }
        ],
    },
    "options": [
        {
            "label": "Stay quietly dead",
            "description": "Take the music money.",
            "critical_failure": "You're spotted buying milk and the label sues.",
            "failure": "A fan recognises your walk.",
            "mild_failure": "A dull month in a hat.",
            "mild_success": "The cheques arrive.",
            "success": "You stay silent and make a lot of money.",
            "critical_success": "You release a 'lost recording' and it sells more than all the others.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "money": "+XL",
            },
            "failure_effects": {
                "money": "-M",
                "stress": "+M",
            },
        },
        {
            "label": "Make a miraculous return",
            "description": "Smoke machine and all.",
            "critical_failure": "The smoke machine sets off the alarm and nobody sees you.",
            "failure": "Fans ask for refunds.",
            "mild_failure": "A muted welcome.",
            "mild_success": "A decent comeback.",
            "success": "The crowd goes wild.",
            "critical_success": "The greatest return in music. They want to know how you did it.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "social": "+L",
            },
            "failure_effects": {
                "happiness": "-M",
            },
        },
    ],
}
