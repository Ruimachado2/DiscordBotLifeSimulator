# Christmas dinner for a vampire.

EVENT = {
    "id": "vampire_christmas_garlic",
    "title": "Garlic in the Stuffing",
    "description": "Christmas dinner is served. Everyone is watching you with a full plate. You can smell it from here: there is garlic in the stuffing.",
    "season": "festive",
    "forms": ["vampire"],
    "weight": 3,
    "conditions": {},
    "options": [
        {
            "label": "Hide it in your napkin",
            "description": "A classic.",
            "critical_failure": "The napkin catches fire.",
            "failure": "A dog under the table eats it and breathes on you.",
            "mild_failure": "Some gets on your lip and it swells.",
            "mild_success": "Nobody notices.",
            "success": "A perfect sleight of hand.",
            "critical_success": "You make the whole plateful vanish and are praised for your appetite.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+M",
            },
        },
        {
            "label": "Eat it to be polite",
            "description": "It's Christmas.",
            "critical_failure": "You leave through the ceiling.",
            "failure": "You hiss at your aunt.",
            "mild_failure": "You sweat smoke quietly.",
            "mild_success": "You manage one mouthful.",
            "success": "It stings, but everyone's delighted.",
            "critical_success": "It turns out they used leek. Best dinner since you grew the fangs.",
            "difficulty": "hard",
            "checks": {
                "health": 1,
            },
            "effects": {
                "social": "+L",
            },
            "failure_effects": {
                "health": "-M",
                "social": "-S",
            },
        },
    ],
}
