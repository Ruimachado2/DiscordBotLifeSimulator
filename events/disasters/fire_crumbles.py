# A toaster with a grudge and a fire.

EVENT = {
    "id": "disaster_fire_crumbles",
    "title": "Who Started It?",
    "description": "Through the smoke you can hear a small, satisfied ding. Crumbles is sitting by the hottest part of the fire with its lever down.",
    "no_tokens": True,
    "weight": 3,
    "conditions": {
        "flags": ["disaster_fire", "toaster_grudge"],
    },
    "options": [
        {
            "label": "Unplug it",
            "description": "If you can reach the plug.",
            "critical_failure": "It's plugged into nothing. It dings, and the fire doubles.",
            "failure": "It bites the cable and pulls it away from you. The fire spreads.",
            "mild_failure": "You unplug the lamp. The fire spreads.",
            "mild_success": "You pull the plug, and the fire gives up.",
            "success": "Out comes the plug and, oddly, out goes the fire.",
            "critical_success": "Crumbles is so surprised that it puts the fire out itself, to prove it can.",
            "checks": {
                "fitness": 1,
            },
            "sets": {
                "flags": ["-disaster_fire"],
            },
            "failure_sets": {
                "flags": ["spread_fire"],
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Apologise, sincerely",
            "description": "Now would be a good time.",
            "critical_failure": "It plays your apology back in a sarcastic ding.",
            "failure": "It isn't listening. The fire spreads.",
            "mild_failure": "It wants it in writing. The paper catches.",
            "mild_success": "It accepts, coldly, and lets the fire die.",
            "success": "It pops up a slice of forgiveness. The fire goes out.",
            "critical_success": "It weeps crumbs, the fire goes out and the grudge is over.",
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
            "sets": {
                "flags": ["-disaster_fire"],
            },
            "failure_sets": {
                "flags": ["spread_fire"],
            },
            "critical_success_sets": {
                "flags": ["-toaster_grudge"],
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": 20,
            },
        },
    ],
}
