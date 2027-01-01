# L Plates and Love

EVENT = {
    "id": "home_partner_teaches",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "experiences": ["-driving"],
        "partner": ["dating", "married"],
    },
    "weight": 5,
    "title": "L Plates and Love",
    "description": "{partner} has stuck L plates on a borrowed car. 'We'll be fine,' they say. 'We're very solid.'",
    "options": [
        {
            "label": "Trust them completely",
            "description": "What could go wrong.",
            "critical_success": "They're a born teacher. You pass, and you're more in love than ever.",
            "success": "You pass your test, and you're both still smiling.",
            "mild_success": "You pass, after one very frosty drive home.",
            "mild_failure": "You stall on a junction and they go very quiet.",
            "failure": "You don't speak until supper.",
            "critical_failure": "The borrowed car ends up through a hedge and into a greenhouse, and {partner} on the verge, facing away. You're paying for the lot.",
            "money_lost": {"critical_failure": -220},
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "checks": {
                "stress": -1,
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Set ground rules",
            "description": "No gasping.",
            "critical_success": "Not one gasp. You pass with flying colours.",
            "success": "The rules hold and you pass.",
            "mild_success": "You pass. There were three gasps.",
            "mild_failure": "They gasp at once, and the lesson ends.",
            "failure": "You argue about the rules until it's dark.",
            "critical_failure": "The rule book is thrown out of the window, then the L plates.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "easy",
            "failure_effects": {
                "stress": 15,
            },
        },
        {
            "label": "Hire a stranger instead",
            "description": "Protect the relationship.",
            "critical_success": "The stranger is brilliant, and you surprise {partner} by driving them to tea.",
            "success": "You pass, and the relationship is unharmed.",
            "mild_success": "You pass, though {partner} is a bit sniffy about it.",
            "mild_failure": "You fail and {partner} says 'I'd have taught you that'.",
            "failure": "The instructor cancels three times.",
            "critical_failure": "You fail right outside the window where {partner} is waving.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
                "money": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Let them drive you for ever",
            "description": "Chauffeur by marriage, or nearly.",
            "critical_success": "They say they love it, and get a peaked cap.",
            "success": "They don't mind a bit.",
            "mild_success": "They mind slightly.",
            "mild_failure": "They mention petrol.",
            "failure": "They leave you at the shops.",
            "critical_failure": "They issue a timetable and a list of charges.",
            "effects": {
                "stress": "-M",
            },
            "difficulty": "easy",
            "checks": {
                "social": 1,
            },
        },
    ],
}
