# A dent, and who left it.

EVENT = {
    "id": "car_goose_note",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "flags": [
            "item_car",
        ],
    },
    "title": "A Note on the Windscreen",
    "description": "There's a beak-shaped dent in your car door and a note under the wiper. It says: 'YOU WERE IN MY SPACE.' It's signed with a webbed footprint.",
    "options": [
        {
            "label": "Leave a polite reply",
            "description": "And some bread.",
            "critical_success": "A goose returns with a full apology and a voucher for the car wash.",
            "success": "The geese accept. The space is now 'shared', on their terms.",
            "mild_success": "A truce: you park two inches to the left for ever.",
            "mild_failure": "They accept the apology but not the handwriting.",
            "failure": "The bread is taken and a second dent is left as a receipt.",
            "critical_failure": "Your reply is judged sarcastic. By morning there are dents on all four doors.",
            "effects": {
                "money": "-XS",
                "happiness": "+S",
            },
            "checks": {
                "social": 1,
            },
            "standing": {
                "success": {
                    "geese": "+1",
                },
                "critical_success": {
                    "geese": "+2",
                },
                "critical_failure": {
                    "geese": "-1",
                },
            },
            "money_lost": {
                "critical_failure": "-M",
            },
        },
        {
            "label": "Park there again, on purpose",
            "description": "It's a public road.",
            "critical_success": "The geese are so impressed they guard your car from then on.",
            "success": "The geese back down. You've never felt so alive.",
            "mild_success": "You hold the space, eating sandwiches in the car all afternoon.",
            "mild_failure": "You win the space and lose a wing mirror.",
            "failure": "You come back to feathers, dents and something on the handle.",
            "critical_failure": "The whole flock sits on the roof until the roof gives in.",
            "effects": {
                "happiness": "+M",
                "stress": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "difficulty": "hard",
            "standing": {
                "failure": {
                    "geese": "-1",
                },
                "mild_success": {
                    "geese": "-1",
                },
                "success": {
                    "geese": "-1",
                },
                "critical_failure": {
                    "geese": "-2",
                },
            },
            "money_lost": {
                "critical_failure": "-M",
                "mild_failure": "-S",
            },
        },
        {
            "label": "Pop the dent out yourself",
            "description": "With a plunger.",
            "critical_success": "Pop! And the plunger takes an old scratch with it.",
            "success": "Pop! As good as new.",
            "mild_success": "It comes out with a noise like a kettle drum, nearly smooth.",
            "mild_failure": "You get half of it out. It now looks like a different dent.",
            "failure": "The dent stays and the paint leaves.",
            "critical_failure": "The plunger sticks. You drive round with it for a month.",
            "effects": {
                "intelligence": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
    ],
}
