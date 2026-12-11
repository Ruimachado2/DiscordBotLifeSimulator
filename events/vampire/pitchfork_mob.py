# The Mob with Pitchforks

EVENT = {
    "id": "vamp_pitchfork_mob",
    "forms": ["vampire"],
    "weight": 1.5,
    "weight_grows": 0.5,
    "no_tokens": True,
    "title": "The Mob with Pitchforks",
    "description": (
        "A crowd of villagers is marching up your road with flaming "
        "torches and pitchforks. Someone has a banner that says "
        "'NO VAMPIRES IN OUR VILLAGE (PLEASE)'.\n\n"
        "It's very polite for a mob. But they've definitely got your "
        "address."
    ),
    "options": [
        {
            "label": "Address the mob from the balcony",
            "description": "A rousing speech about tolerance.",
            "success": "Your speech is so moving that the mob turns their torches into a candlelit vigil. You're made honorary villager.",
            "failure": "Someone throws a pitchfork during the speech. It's not a good throw, but it's a good enough throw.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"health": "-S", "social": "+L", "stress": "-M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Gave an inspiring speech to the angry mob, who were not inspired"
        },
        {
            "label": "Escape through the secret tunnel",
            "description": "Every vampire has a secret tunnel.",
            "success": "The tunnel leads to the pub. You have a quiet drink while the mob searches your empty house.",
            "failure": "The tunnel has caved in. You're stuck halfway with your feet sticking out of a flower bed.",
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"health": "-S", "stress": "-M"},
            "failure_effects": {"health": "-L", "stress": "+M"}
        },
        {
            "label": "Bribe them to go home",
            "description": "Everyone has their price.",
            "success": "Each villager gets an envelope and a free bottle of wine. The mob dissolves into a pleasant street party.",
            "failure": "They take the money and then come back for more the next week.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"money": "-L", "stress": "-M"},
            "failure_effects": {"money": "-M"}
        },
        {
            "label": "Join the mob",
            "description": "Grab a torch. Blend in.",
            "success": "You march with them all night, shouting 'where is the vampire?' louder than anyone. They give up at dawn and you go home.",
            "failure": "The sun comes up while you're still marching. The mob finds its vampire.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"health": "-S", "happiness": "+M", "social": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Joined the mob hunting the vampire and lost track of time until sunrise"
        }
    ]
}
