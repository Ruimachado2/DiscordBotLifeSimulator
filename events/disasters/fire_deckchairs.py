# A fire, and neighbours who don't like you.

EVENT = {
    "id": "disaster_fire_deckchairs",
    "faction": "neighbours",
    "title": "Front Row Seats",
    "description": "The neighbours have noticed the fire. They've brought deckchairs, a flask and, in one case, binoculars.",
    "no_tokens": True,
    "weight": 3,
    "conditions": {
        "flags": ["disaster_fire"],
        "rep": {
            "neighbours": {
                "max": -4,
            },
        },
    },
    "options": [
        {
            "label": "Ask nicely for help",
            "description": "Swallow your pride.",
            "critical_failure": "They ask you to move, you're blocking the view.",
            "failure": "One offers you a biscuit. The fire spreads.",
            "mild_failure": "They give you marks out of ten.",
            "mild_success": "One sighs and fetches a hose.",
            "success": "They give in. The fire is out, and they're only a bit smug.",
            "critical_success": "Years of quarrels are forgotten. You put it out together.",
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
            "sets": {
                "flags": ["-disaster_fire"],
                "rep": {
                    "neighbours": "+1",
                },
            },
            "failure_sets": {
                "flags": ["spread_fire"],
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": 20,
                "happiness": "-S",
            },
        },
        {
            "label": "Sell tickets",
            "description": "If they want a show.",
            "critical_failure": "They demand a refund and the fire takes the shed.",
            "failure": "Nobody pays. The fire spreads.",
            "mild_failure": "You make a few pennies and lose a fence.",
            "mild_success": "You make enough for an extinguisher and use it.",
            "success": "A full house. The takings buy a very good extinguisher.",
            "critical_success": "They pay, cheer and then help, because a show needs a finale.",
            "checks": {
                "intelligence": 1,
            },
            "sets": {
                "flags": ["-disaster_fire"],
            },
            "failure_sets": {
                "flags": ["spread_fire"],
            },
            "effects": {
                "money": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
