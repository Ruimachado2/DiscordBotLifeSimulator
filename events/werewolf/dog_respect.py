# The household pet sees its owner in a new light.

EVENT = {
    "id": "werewolf_dog_respect",
    "title": "A New Leader",
    "description": "{pet} has been watching you since the change. This morning they brought you their favourite toy, laid it at your feet and rolled over.",
    "forms": ["werewolf"],
    "weight": 3,
    "conditions": {
        "pets": {
            "min": 1,
        },
    },
    "options": [
        {
            "label": "Accept leadership of the pack",
            "description": "With dignity.",
            "critical_failure": "You chase the post van together. It goes badly for everyone.",
            "failure": "You fight over the toy and lose.",
            "mild_failure": "{pet} has second thoughts when you ask them to sit.",
            "mild_success": "A pleasant day of being looked up to.",
            "success": "You're obeyed for the first time ever.",
            "critical_success": "{pet} brings every animal on the street to join you. You have followers.",
            "checks": {
                "health": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Share the toy",
            "conduct": "kind",
            "description": "A pack of equals.",
            "critical_failure": "You bite through it. {pet} is heartbroken.",
            "failure": "You play too rough and knock over a lamp.",
            "mild_failure": "You get too into it and they watch, worried.",
            "mild_success": "A nice game.",
            "success": "Best friends, on all fours.",
            "critical_success": "You play until you both collapse in a happy heap.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
