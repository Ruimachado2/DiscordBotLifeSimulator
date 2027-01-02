# A vampire student's night classes.

EVENT = {
    "id": "college_night_classes",
    "title": "Night Classes",
    "description": "You've changed to evening classes. The lecturer closes the blinds, takes one look at you and smiles with very familiar teeth.",
    "forms": ["vampire"],
    "weight": 3,
    "conditions": {
        "flags": ["student"],
    },
    "options": [
        {
            "label": "Sit at the front",
            "description": "Be polite, one to another.",
            "critical_failure": "You're made to demonstrate on the board, as the diagram.",
            "failure": "They give you three hundred years of old reading to catch up on.",
            "mild_failure": "They keep calling you 'young one'.",
            "mild_success": "A useful lecture.",
            "success": "You're top of the class by midnight.",
            "critical_success": "Five centuries of revision tips, free. You'll never fail again.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "academics": "+L",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Join the after-class society",
            "description": "They meet at three in the morning.",
            "critical_failure": "It's a choir. It's a very long choir.",
            "failure": "You're treasurer before you can leave.",
            "mild_failure": "The drinks are tomato juice.",
            "mild_success": "You make a friend or two.",
            "success": "Marvellous company, all of it old.",
            "critical_success": "You're welcomed like lost family.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+L",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
