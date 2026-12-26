# The rival copies the character's new form.

EVENT = {
    "id": "cast_rival_copies",
    "title": "Anything You Can Do",
    "description": "{rival} has arrived looking exactly like you do now, only done with felt, face paint and a great deal of effort.",
    "forms": ["vampire", "werewolf", "zombie", "frog"],
    "weight": 3,
    "conditions": {
        "cast": {
            "rival": "met",
        },
    },
    "options": [
        {
            "label": "Show them how it's done",
            "description": "You're the real thing.",
            "critical_failure": "Theirs is judged the more convincing.",
            "failure": "You overdo it and frighten a queue.",
            "mild_failure": "A draw, which feels like a loss.",
            "mild_success": "The difference is clear enough.",
            "success": "Their ears fall off. Yours don't.",
            "critical_success": "They ask, humbly, for lessons.",
            "checks": {
                "social": 1,
            },
            "sets": {
                "cast": {
                    "rival": "-1",
                },
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "happiness": "-M",
            },
        },
        {
            "label": "Offer them tips",
            "description": "Kill it with kindness.",
            "critical_failure": "They sell your tips as their own.",
            "failure": "They take offence.",
            "mild_failure": "They nod and ignore you.",
            "mild_success": "They're grudgingly grateful.",
            "success": "You spend a surprisingly nice afternoon.",
            "critical_success": "They take the felt off and admit they just wanted to fit in.",
            "checks": {
                "happiness": 1,
            },
            "sets": {
                "cast": {
                    "rival": "+2",
                },
            },
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
