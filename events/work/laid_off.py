# Replaced by a Goat

EVENT = {
    "id": "work_laid_off",
    "stages": ["young_adult", "adult"],
    "conditions": {"income": {"min": 1}},
    "weight": 0.4,
    "title": "Replaced by a Goat",
    "description": (
        "Management has announced \"exciting changes\". Your job will "
        "now be done by Bartleby, a goat in a tiny tie. Early reports "
        "say Bartleby is more productive than the entire department.\n\n"
        "You have until Friday."
    ),
    "options": [
        {
            "label": "Prove you're better than the goat",
            "description": "A head-to-head productivity contest.",
            "success": "You narrowly beat the goat. Bartleby is reassigned to the canteen, where he thrives.",
            "failure": "The goat wins. It also eats your contract.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": "+M", "stress": "+M"},
            "failure_effects": {"happiness": "-M"},
            "failure_sets": {"income": 0}
        },
        {
            "label": "Take the redundancy money",
            "description": "Grab the cheque and run.",
            "success": "The redundancy package is surprisingly generous. You buy a hammock.",
            "failure": "The \"package\" is a voucher for the canteen. Bartleby works there now.",
            "checks": {"social": 1},
            "effects": {"money": "+XL", "stress": "-S"},
            "sets": {"income": 0},
            "failure_sets": {"income": 0}
        },
        {
            "label": "Befriend the goat",
            "description": "If you can't beat him, manage him.",
            "success": "You become the goat's personal assistant. Bartleby insists you get a raise.",
            "failure": "The goat doesn't need friends. It headbutts you out of the building.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "sets": {"income": "+2"},
            "failure_sets": {"income": 0}
        },
        {
            "label": "Start a rival goat business",
            "description": "Goats as a service. You saw it first.",
            "success": "Your goat agency is a hit. Every company in town wants one. You're the boss now.",
            "failure": "Your goats unionise on day one and demand better hay.",
            "checks": {"intelligence": 1, "money": 1},
            "difficulty": "hard",
            "effects": {"money": "+M", "stress": "+M"},
            "failure_effects": {"money": "-L"},
            "sets": {"income": 15},
            "failure_sets": {"income": 0}
        }
    ]
}
