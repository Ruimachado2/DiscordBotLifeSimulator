# Two words too many.

EVENT = {
    "id": "small_you_too",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "weight": 1.5,
    "title": "You Too",
    "description": "The waiter says, 'Enjoy your meal.' You say, 'You too.' He thinks about this, pulls out a chair and sits down.",
    "options": [
        {
            "label": "Share your dinner",
            "description": "You said it, so mean it.",
            "critical_failure": "He eats everything and sends you the bill for his time.",
            "failure": "He complains about the food to you.",
            "mild_failure": "He takes the chips and leaves the peas.",
            "mild_success": "A slightly stiff but pleasant meal.",
            "success": "Lovely company. Dessert is on the house.",
            "critical_success": "He's the owner's son. You never pay for a pudding again.",
            "effects": {
                "social": "+M",
                "money": "-XS",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Explain the mistake",
            "description": "In detail.",
            "critical_failure": "You explain for so long that the chef comes out to listen, and sits down too.",
            "failure": "He looks hurt, and your soup arrives cold.",
            "mild_failure": "He leaves, slowly, looking at you the whole time.",
            "mild_success": "He understands. Mostly.",
            "success": "You both laugh it off.",
            "critical_success": "He admits he once said 'love you' to a customer. You're friends now.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Eat very fast and leave",
            "description": "No chewing.",
            "critical_failure": "Hiccups, indigestion, and he walks you home.",
            "failure": "You choke on a crouton. He pats your back and stays.",
            "mild_failure": "You leave half of it behind.",
            "mild_success": "Out in six minutes.",
            "success": "A new personal best.",
            "critical_success": "He's so impressed he wraps pudding for the road.",
            "effects": {
                "happiness": "+XS",
            },
            "failure_effects": {
                "health": "-XS",
                "stress": "+S",
            },
        },
    ],
}
