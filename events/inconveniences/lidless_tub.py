# Nineteen tubs.

EVENT = {
    "id": "small_lidless_tub",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "weight": 1.5,
    "title": "No Lid Fits",
    "description": "You have nineteen plastic tubs and twenty-three lids. Not one fits. Something in the cupboard is taking them.",
    "options": [
        {
            "label": "Try every combination",
            "description": "Science.",
            "critical_failure": "The cupboard collapses on lid three hundred.",
            "failure": "Four hours, no matches, one cut thumb.",
            "mild_failure": "You find one pair, for the tiny tub you never use.",
            "mild_success": "Six matches. A good evening's work.",
            "success": "Every tub has a lid. You take a photo.",
            "critical_success": "Every tub has a lid, and you find money in the last one.",
            "effects": {
                "intelligence": "+S",
                "stress": "+XS",
            },
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Throw them all out and start again",
            "description": "No mercy.",
            "critical_failure": "The bin men refuse them, and the new set has no lids either.",
            "failure": "The new ones don't fit each other.",
            "mild_failure": "You keep 'just three'. By Friday there are nineteen.",
            "mild_success": "A fresh start, mostly.",
            "success": "Matching tubs. You feel like a grown-up.",
            "critical_success": "Your cupboard is so tidy people come to look.",
            "effects": {
                "stress": "-M",
                "money": "-XS",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Wait up and catch whatever it is",
            "description": "With a torch.",
            "critical_failure": "Something small and fast takes the torch too.",
            "failure": "You doze off. Two more lids are gone.",
            "mild_failure": "You hear a click. Nothing else.",
            "mild_success": "You see a lid roll under the fridge. Partial victory.",
            "success": "You catch a draught with very good aim and seal it off.",
            "critical_success": "At midnight, every missing lid is returned in a neat stack.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "difficulty": "hard",
        },
    ],
}
