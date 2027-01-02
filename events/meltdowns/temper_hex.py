# A meltdown while holding a witch's powers.

EVENT = {
    "id": "meltdown_temper_hex",
    "title": "Somebody Will Be a Frog",
    "description": "MELTDOWN. It's one thing too many. Your fingers are sparking green and the next person to say 'calm down' is very much at risk.",
    "meltdown": True,
    "no_tokens": True,
    "forms": ["human"],
    "weight": 3,
    "conditions": {
        "flags": ["witch_powers"],
    },
    "options": [
        {
            "label": "Aim at the furniture",
            "description": "Better a footstool than a friend.",
            "critical_failure": "It bounces off the mirror. You're the frog.",
            "failure": "Every chair you own is now a toad.",
            "mild_failure": "The sofa goes green and damp.",
            "mild_success": "One cushion hops away. You feel better.",
            "success": "A lamp becomes a very surprised frog, and the rage passes.",
            "critical_success": "You turn the whole ironing pile into frogs. Pure peace.",
            "checks": {
                "intelligence": 1,
            },
            "critical_failure_sets": {
                "form": "frog",
            },
            "effects": {
                "stress": "-L",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Sit on your hands and count",
            "description": "To a very large number.",
            "critical_failure": "You reach nine and turn the post box into a frog, with the post in it.",
            "failure": "Your trousers hop off.",
            "mild_failure": "You lose count and start again, angrier.",
            "mild_success": "You make it to a hundred, and it fades.",
            "success": "Calm arrives at forty. Nobody hops.",
            "critical_success": "You're so calm that a passing frog turns back into a grateful stranger.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
                "social": "-S",
            },
        },
    ],
}
