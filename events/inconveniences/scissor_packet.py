# Scissors need scissors.

EVENT = {
    "id": "small_scissor_packet",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "weight": 1.5,
    "title": "To Open, Cut Here",
    "description": "You've bought scissors. They're sealed in thick plastic. The instructions say to cut along the dotted line.",
    "options": [
        {
            "label": "Use your teeth",
            "description": "What could go wrong?",
            "critical_failure": "A trip to the dentist, and the packet is unharmed.",
            "failure": "You chip a tooth and dent the plastic.",
            "mild_failure": "You get one corner open and cut your lip on it.",
            "mild_success": "It breaks open, in the end, with a noise you'll remember.",
            "success": "One bite, like a pro.",
            "critical_success": "One bite, and a passer-by offers you a job opening crisps.",
            "effects": {
                "happiness": "+S",
            },
            "checks": {
                "health": 1,
            },
            "failure_effects": {
                "health": "-S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Borrow a neighbour's scissors",
            "description": "Swallow your pride.",
            "critical_failure": "Their scissors are also in a packet. You've both been at it since noon.",
            "failure": "They want to know why you don't own any. You point. They don't laugh.",
            "mild_failure": "They lend you nail clippers.",
            "mild_success": "Done, after a long chat about their hip.",
            "success": "Snip. Returned with thanks.",
            "critical_success": "They give you their spare pair and a slice of cake.",
            "effects": {
                "social": "+S",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "stress": "+S",
            },
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
            },
        },
        {
            "label": "Stab it with a biro",
            "description": "Improvise.",
            "critical_failure": "The biro explodes. You're blue for a week.",
            "failure": "The biro snaps. The plastic smiles.",
            "mild_failure": "You make forty small holes.",
            "mild_success": "A ragged opening, but an opening.",
            "success": "You find the weak spot first time.",
            "critical_success": "You find the weak spot, and write to the company, who send a hamper.",
            "effects": {
                "intelligence": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
    ],
}
