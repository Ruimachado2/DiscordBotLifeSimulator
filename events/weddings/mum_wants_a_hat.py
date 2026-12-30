# Mum Has Bought a Hat

EVENT = {
    "id": "wed_mum_wants_a_hat",
    "stages": ["young_adult", "adult"],
    "conditions": {
        "partner": "dating",
    },
    "weight": 3,
    "title": "Mum Has Bought a Hat",
    "description": "Mum has bought an enormous hat. 'No pressure,' she says, setting it on the table between you and {partner}.",
    "options": [
        {
            "label": "Give her an occasion for it",
            "description": "Well, {partner}?",
            "critical_success": "{partner} says yes over the hat. The wedding is splendid and the hat gets its own photograph.",
            "success": "You're married by summer. Mum wears the hat to every part of it.",
            "mild_success": "You're married, though Mum is under the impression it was her idea, and will be for life.",
            "mild_failure": "{partner} says they won't be proposed to by a hat.",
            "failure": "{partner} goes home early. The hat stays.",
            "critical_failure": "You ask in such a panic that you appear to be proposing to Mum.",
            "sets": {
                "partner": "married",
            },
            "effects": {
                "happiness": "+L",
                "social": "+M",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Wear the hat yourself",
            "description": "Defuse the situation.",
            "critical_success": "Everyone cries laughing and the subject is closed for a year.",
            "success": "It suits you, annoyingly.",
            "mild_success": "It gets a laugh.",
            "mild_failure": "Mum is not amused.",
            "failure": "You sit on it.",
            "critical_failure": "It blows out of the window and lands in the road.",
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "checks": {
                "happiness": 1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Tell her it's your business",
            "description": "Kindly but firmly.",
            "critical_success": "Mum apologises and returns the hat for something for your kitchen.",
            "success": "She takes it well. {partner} squeezes your hand.",
            "mild_success": "She takes it fairly well.",
            "mild_failure": "She sighs for the rest of the meal.",
            "failure": "She cries into the hat.",
            "critical_failure": "She rings every relative you have.",
            "conduct": "honest",
            "effects": {
                "stress": "-M",
                "happiness": "+XS",
            },
            "checks": {
                "stress": -1,
            },
        },
        {
            "label": "Change the subject to Dad",
            "description": "Has he got a suit?",
            "critical_success": "Mum spends the whole afternoon measuring Dad. You're free.",
            "success": "The distraction is complete.",
            "mild_success": "It buys you ten minutes.",
            "mild_failure": "Dad says he likes the hat.",
            "failure": "Dad agrees with her.",
            "critical_failure": "Dad produces a suit he bought to match.",
            "effects": {
                "intelligence": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "conduct": "shifty",
        },
    ],
}
