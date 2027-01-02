# News from the fund.

EVENT = {
    "id": "money_hamster_report",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "flags": [
            "invest_hamster",
        ],
    },
    "weight": 0.8,
    "title": "A Letter From the Fund",
    "description": "The hamster money fund has sent you its report, which comes every three months. It has been chewed. The only words left are 'exciting', 'sorry' and 'wheel'.",
    "options": [
        {
            "label": "Demand a meeting",
            "description": "With the hamster.",
            "critical_success": "The hamster pays you a loyalty bonus out of its cheek.",
            "success": "The hamster shows you its whole wheel. You're impressed.",
            "mild_success": "You're reassured, without quite knowing why.",
            "mild_failure": "You meet. It washes its face throughout.",
            "failure": "The hamster is 'unavailable'. It's visibly asleep.",
            "critical_failure_effects": {"health": -15, "social": -15},
            "critical_failure": "You're bitten in front of the other investors.",
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
        {
            "label": "Get out now",
            "description": "Before anything else gets chewed.",
            "critical_success": "You're out, and the hamster sends flowers.",
            "success": "You're out, at a nice moment.",
            "mild_success": "You're out, cleanly.",
            "mild_failure": "You're out, though the manager looks wounded.",
            "failure": "You get your money out, while the hamster squeaks sadly at you.",
            "critical_failure": "The paperwork has been eaten. You're out, after three visits.",
            "effects": {
                "stress": "-S",
            },
            "choice_sets": {
                "flags": [
                    "cash_out_hamster",
                ],
            },
        },
        {
            "label": "Trust the hamster",
            "description": "It has never lied to you.",
            "critical_success": "A second, unchewed page turns up: all good news.",
            "success": "You keep believing, and that feels good enough.",
            "mild_success": "You sleep soundly.",
            "mild_failure": "You decide 'exciting' matters more than 'sorry', only just.",
            "failure": "You lie awake thinking about the word 'sorry'.",
            "critical_failure": "You frame the report upside down and only then see the word 'oh'.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
