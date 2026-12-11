# An Invitation to the Castle

EVENT = {
    "id": "vamp_castle_invitation",
    "conditions": {"form": "human"},
    "stages": ["young_adult", "adult", "senior"],
    "weight": 0.12,
    "once": True,
    "title": "An Invitation to the Castle",
    "description": (
        "A black envelope sealed with red wax arrives. You are invited to "
        "a dinner party at Castle Grimsby, hosted by a Count you have "
        "never heard of.\n\n"
        "The dress code is 'formal, with cape'. The dinner starts at "
        "midnight. The menu just says 'you'll see'."
    ),
    "options": [
        {
            "label": "Accept the Count's offer of eternal life",
            "description": "Never age. Never get ill. Never see the sun.",
            "success": "The Count bites you, very politely. You wake in a coffin feeling fabulous and immortal. You'll never die of old age, but people will come looking for you.",
            "failure": "The Count changes his mind halfway through and you just get a hickey. It doesn't fade for weeks.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "health": "+L"},
            "failure_effects": {"social": "-S"},
            "sets": {"form": "vampire"}
        },
        {
            "label": "Go for the food, leave before dessert",
            "description": "Free dinner. Quick exit.",
            "success": "The food is amazing and you slip away before 'dessert', which you suspect was going to be you.",
            "failure": "Dessert arrives early. It is you. You wake up pale, thirsty and allergic to garlic bread.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M", "money": "+XS"},
            "failure_sets": {"form": "vampire"}
        },
        {
            "label": "Bring a garlic baguette as a gift",
            "description": "Polite and protective.",
            "success": "The Count hisses, retreats and spends the evening sulking in a turret. Everyone else has a lovely time.",
            "failure": "The Count is not a vampire, just Italian and very offended by your baguette. Awkward.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"social": "-M"}
        },
        {
            "label": "Decline politely",
            "description": "RSVP: no thank you, I have a thing.",
            "success": "The Count sends a gracious card back and a bottle of very old, very red wine. You don't drink it.",
            "failure": "The Count is hurt. Bats circle your house every night for a month.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"}
        }
    ]
}
