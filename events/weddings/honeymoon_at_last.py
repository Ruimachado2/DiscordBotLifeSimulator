# The Honeymoon You Never Had

EVENT = {
    "id": "wed_honeymoon_at_last",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "partner": "married",
    },
    "weight": 2,
    "once": True,
    "title": "The Honeymoon You Never Had",
    "description": "{partner} has found the old jar marked HONEYMOON. It contains more buttons than money, but there is enough for something.",
    "options": [
        {
            "label": "A week by the sea",
            "description": "Sticks of rock and deck chairs.",
            "critical_success": "Seven days of sun, and you both come back looking ten years younger.",
            "success": "A glorious week.",
            "mild_success": "It rains, but you find a very good café.",
            "mild_failure": "The guest house has one towel.",
            "failure": "The guest house has one bed, and a parrot in it.",
            "critical_failure": "You go on the wrong coach and spend a week at a paperclip museum.",
            "effects": {
                "happiness": "+L",
                "stress": "-L",
                "money": "-M",
            },
        },
        {
            "label": "A night in the posh hotel",
            "description": "Robes and tiny soaps.",
            "critical_success": "They upgrade you to the suite and send up a cake.",
            "success": "Pure luxury.",
            "mild_success": "Lovely, though the pillows are enormous.",
            "mild_failure": "You can't work the shower.",
            "failure": "You're seated next to a conference about drains.",
            "critical_failure": "The fire alarm goes three times and you meet everyone in your robes.",
            "effects": {
                "happiness": "+L",
                "stress": "-M",
                "money": "-M",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Camp in the garden",
            "description": "Romance on a budget.",
            "critical_success": "Stars, cocoa and not one biting insect. Best holiday ever.",
            "success": "A very sweet night.",
            "mild_success": "The ground is hard but the company is good.",
            "mild_failure": "The tent leans.",
            "failure": "It floods.",
            "critical_failure": "A hedgehog moves into the sleeping bag and won't leave.",
            "effects": {
                "happiness": "+M",
                "fitness": "+S",
            },
            "checks": {
                "happiness": 1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Spend the jar on the house",
            "description": "Practical love.",
            "critical_success": "The new shelves are so fine that {partner} calls them the most romantic thing you've done.",
            "success": "A sensible, satisfying job.",
            "mild_success": "It's a decent shelf.",
            "mild_failure": "{partner} really wanted a stick of seaside rock.",
            "failure": "The shelf falls down that night.",
            "critical_failure": "The drill finds a pipe, and the honeymoon is spent mopping.",
            "money_lost": {
                "critical_failure": "-S",
            },
            "effects": {
                "intelligence": "+S",
                "stress": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
    ],
}
