# Your best friend hides you from the shopkeeper.

EVENT = {
    "id": "ambush_shopkeeper_friend",
    "title": "The shopkeeper is coming up the path",
    "description": "Your best friend is already here, holding a lampshade. 'Don't argue,' they say. 'I've seen how you hide from the shopkeeper.'",
    "ambush": "shopkeeper",
    "no_tokens": True,
    "weight": 3,
    "conditions": {
        "flags": ["best_friend"],
    },
    "options": [
        {
            "label": "Wear the lampshade",
            "description": "Stand very still.",
            "critical_failure": "Your friend points straight at you to show how well you're hidden.",
            "failure": "Your foot sticks out. Your friend tells them whose foot it definitely isn't.",
            "mild_failure": "You sneeze, and have to run for it.",
            "mild_success": "The lampshade holds, just, until they give up.",
            "success": "You make an excellent lamp. They leave and don't come back.",
            "critical_success": "You're so convincing that they switch you on, apologise and cross you off their list.",
            "checks": {
                "stress": -1,
            },
            "sets": {
                "flags": ["-wanted_shopkeeper"],
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
                "health": -15,
            },
        },
        {
            "label": "Let your friend do the talking",
            "description": "What could go wrong?",
            "critical_failure": "They invite everyone in.",
            "failure": "They confess to things you haven't even done.",
            "mild_failure": "They talk until you're all exhausted.",
            "mild_success": "They talk about their verrucas until everyone leaves.",
            "success": "A masterpiece of nonsense. The hunt is called off.",
            "critical_success": "They talk so beautifully that you're sent a written apology.",
            "checks": {
                "social": 1,
            },
            "sets": {
                "flags": ["-wanted_shopkeeper"],
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+M",
                "money": "-S",
            },
        },
    ],
}
