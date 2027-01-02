# Letters Right Through

EVENT = {
    "id": "sea_stick_of_rock",
    "title": "Letters Right Through",
    "description": "The rock shop will put any word you like through the middle of a stick of sweet seaside rock. The maker is waiting, sleeves rolled, and there's a queue.",
    "options": [
        {
            "label": "Your own name",
            "description": "{name}, all the way through.",
            "critical_success": "It's so beautiful that he puts one in the window and pays you every time he sells a copy.",
            "success": "Every letter crisp. You can't bear to eat it.",
            "mild_success": "One letter is a bit wobbly.",
            "mild_failure": "It's spelt slightly wrong.",
            "failure": "It says somebody else's name entirely.",
            "critical_failure": "You crack a tooth on your own initial.",
            "effects": {
                "happiness": "+M",
                "money": "-XS",
            },
            "failure_effects": {
                "happiness": "-S",
                "health": "-XS",
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
        {
            "label": "A rude word",
            "description": "A mild one.",
            "critical_success": "He laughs so much that he gives you a box for free and some of the money from the copies.",
            "success": "The whole queue giggles.",
            "mild_success": "He does 'BOTHER' instead.",
            "mild_failure": "He gives you a long look and makes one that says 'MANNERS'.",
            "failure": "The vicar is behind you and reads it aloud.",
            "critical_failure": "You're barred from the shop and the story goes round the town.",
            "effects": {
                "happiness": "+L",
                "money": "-XS",
            },
            "failure_effects": {
                "social": "-M",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "standing": {
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
        },
        {
            "label": "Ask to have a go",
            "description": "Pull the sugar yourself.",
            "critical_success": "You're a natural, and he offers you a paid Saturday on the spot.",
            "success": "You roll a perfectly passable stick.",
            "mild_success": "The letters are inside out but edible.",
            "mild_failure": "You get stuck to the table.",
            "failure": "Hot sugar, bare wrist.",
            "critical_failure": "The whole batch ends up on the floor and you're charged for it.",
            "effects": {
                "intelligence": "+M",
                "fitness": "+XS",
            },
            "failure_effects": {
                "health": -20,
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Just a plain one",
            "description": "No fuss.",
            "critical_success": "Inside, by some mistake, it reads 'LUCKY', and that week you are.",
            "success": "A good honest stick of rock.",
            "mild_success": "A bit soft.",
            "mild_failure": "It's stuck to the bag.",
            "failure": "It's the hard sort and your jaw aches.",
            "critical_failure": "It pulls a filling clean out, and the dentist charges by the crumb.",
            "critical_failure_effects": {"health": -15},
            "money_lost": {"critical_failure": -90},
            "effects": {
                "happiness": "+S",
                "money": "-XS",
            },
            "failure_effects": {
                "health": -15,
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
