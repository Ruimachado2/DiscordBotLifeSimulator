# Flumpanian customs meets a zombie.

EVENT = {
    "id": "flumpania_perishable",
    "title": "Anything Perishable?",
    "description": "The border guard has a new form and one question. 'Are you,' he reads, holding his spoon ready, 'perishable?' (Will you go bad, like old food?)",
    "forms": ["zombie"],
    "place": "flumpania",
    "weight": 3,
    "conditions": {},
    "options": [
        {
            "label": "Say you're well preserved",
            "description": "Hardly off at all.",
            "critical_failure": "An ear falls on the form. You're stamped as compost.",
            "failure": "He sniffs you and reaches for the big stamp.",
            "mild_failure": "You're put in the cool room with the cheese for the day.",
            "mild_success": "He lets you through with a sticker: EAT SOON.",
            "success": "He stamps you as vintage, with respect.",
            "critical_success": "You're declared a famous national food and given an honorary feather.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Show him the soup regulations",
            "description": "Zombies aren't on the list.",
            "critical_failure": "You're on page two.",
            "failure": "He reads all of it, aloud, slowly.",
            "mild_failure": "He finds a footnote and fines you a turnip.",
            "mild_success": "He can't find a rule, and shrugs.",
            "success": "A flawless legal point. He salutes.",
            "critical_success": "He rewrites the law with you as the example of good practice.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
