# The little brother wants to be a frog.

EVENT = {
    "id": "family_brother_frog",
    "title": "Do Me Next",
    "description": "Your little brother has found out about the frog business. 'Do me,' he says. 'Just for an afternoon. Do me or I'm telling.'",
    "forms": ["human"],
    "weight": 3,
    "conditions": {
        "flags": ["witch_powers"],
    },
    "options": [
        {
            "label": "Give him his afternoon",
            "conduct": "kind",
            "description": "He did ask nicely. Once.",
            "critical_failure": "You miss him and hit your mum's handbag. It's hopping.",
            "failure": "He comes back with everything but the tongue.",
            "mild_failure": "He gets only green feet and is very angry.",
            "mild_success": "A short, damp afternoon. He's satisfied.",
            "success": "He has the best day of his life and owes you for ever.",
            "critical_success": "He returns with a frog medal and never tells a soul anything again.",
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": 25,
            },
        },
        {
            "label": "Fake it",
            "conduct": "shifty",
            "description": "A green felt-tip and some confidence.",
            "critical_failure": "He tells everyone, with drawings.",
            "failure": "The felt-tip is permanent. Your mum notices.",
            "mild_failure": "He isn't fooled for a second.",
            "mild_success": "He half believes it.",
            "success": "He hops round the garden all day, utterly convinced.",
            "critical_success": "He still thinks he remembers being a frog. So does your mum.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
        },
    ],
}
