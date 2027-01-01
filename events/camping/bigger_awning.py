# A Bigger Awning Than Yours

EVENT = {
    "id": "camp_bigger_awning",
    "faction": "neighbours",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "cast": {
            "neighbour": "met",
        },
    },
    "title": "A Bigger Awning Than Yours",
    "description": "{neighbour} has pitched up right beside you, with an awning, fairy lights, a doormat and a very slight air of triumph.",
    "options": [
        {
            "label": "Out-camp them",
            "description": "Bunting. Lanterns. A second doormat.",
            "critical_success": "Your pitch is so magnificent that the campsite photographs it for the brochure and pays you a fee.",
            "success": "{neighbour} looks at your bunting, then at theirs, and goes quiet.",
            "mild_success": "It's a tie, on doormats.",
            "mild_failure": "Your lanterns work for nine minutes.",
            "failure": "Your bunting wraps round their awning and you spend the evening untangling it together, in silence.",
            "critical_failure": "The lot comes down in a gust and takes their awning with it. You owe them an awning.",
            "difficulty": "hard",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "sets": {
                "cast": {
                    "neighbour": "-1",
                },
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "dare_garden_zipline",
                                "option": "retie_the_knots_properly",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "Every guy rope on your pitch pings tight and hung with bunting. {neighbour} looks, then goes quiet.",
                },
            ],
        },
        {
            "label": "Admire it",
            "description": "Swallow your pride and ask about the poles.",
            "critical_success": "They're so delighted that they give you their spare awning, which is better than most houses.",
            "success": "A happy hour under the fairy lights, with a very decent biscuit.",
            "mild_success": "You're given a tour of the zips. All of them.",
            "mild_failure": "They think you're being sarcastic.",
            "failure": "You lean on a pole to admire it and the whole thing folds.",
            "critical_failure": "You spill blackcurrant over the doormat, the groundsheet and their dignity, and pay for the cleaning.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "stress": "-XS",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "cast": {
                    "neighbour": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "neighbour": "-1",
                },
            },
        },
        {
            "label": "Move to the far field",
            "description": "Some distance does everyone good.",
            "critical_success": "The far field has a view, a hammock somebody left and not one single rule.",
            "success": "Peace. Just you, the grass and no fairy lights.",
            "mild_success": "Quiet, but a long way from the tap.",
            "mild_failure": "It's far because it's next to the septic tank.",
            "failure": "Halfway there your tent collapses in full view of {neighbour}.",
            "critical_failure": "The far field has a bull in it, and the bull has opinions about tents. Its opinion of yours is delivered at full gallop, with you zipped inside. {neighbour}'s awning is unharmed.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-XS",
            },
            "deadly": "Argued with a bull from inside a tent",
        },
    ],
}
