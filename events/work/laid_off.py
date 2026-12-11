# Replaced by a Goat

EVENT = {
    "id": "work_laid_off",
    "min_age": 19,
    "max_age": 66,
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
            "effects": {"happiness": 8, "stress": 6},
            "failure_effects": {"happiness": -6},
            "failure_sets": {"income": 0}
        },
        {
            "label": "Take the redundancy money",
            "description": "Grab the cheque and run.",
            "success": "The redundancy package is surprisingly generous. You buy a hammock.",
            "failure": "The \"package\" is a voucher for the canteen. Bartleby works there now.",
            "checks": {"social": 1},
            "effects": {"money": 40, "stress": -4},
            "sets": {"income": 0},
            "failure_sets": {"income": 0}
        },
        {
            "label": "Befriend the goat",
            "description": "If you can't beat him, manage him.",
            "success": "You become the goat's personal assistant. Bartleby insists you get a raise.",
            "failure": "The goat doesn't need friends. It headbutts you out of the building.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": 6, "happiness": 6},
            "failure_effects": {"health": -5},
            "sets": {"income": "+2"},
            "failure_sets": {"income": 0}
        },
        {
            "label": "Start a rival goat business",
            "description": "Goats as a service. You saw it first.",
            "success": "Your goat agency is a hit. Every company in town wants one. You're the boss now.",
            "failure": "Your goats unionise on day one and demand better hay.",
            "checks": {"intelligence": 1, "money": 1},
            "effects": {"money": 15, "stress": 8},
            "failure_effects": {"money": -30},
            "sets": {"income": 15},
            "failure_sets": {"income": 0}
        }
    ]
}
