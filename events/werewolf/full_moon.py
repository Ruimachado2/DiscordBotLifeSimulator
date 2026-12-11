# Full Moon

EVENT = {
    "id": "wolf_full_moon",
    "forms": ["werewolf"],
    "no_vote": True,
    "weight": 3,
    "title": "Full Moon",
    "description": (
        "The moon rises, fat and silver. Your skin itches. Your teeth feel "
        "too big for your mouth. Your clothes, sadly, do not survive.\n\n"
        "Nobody gets a vote tonight. The wolf is in charge."
    ),
    "options": [
        {
            "label": "Howl on the roof",
            "description": "All night. At full volume.",
            "success": "Your howling harmonises perfectly with a neighbour's car alarm. Someone records it. It's oddly beautiful.",
            "failure": "The neighbours set up a petition. It has 400 signatures by breakfast. Several are from dogs.",
            "checks": {"health": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"social": "-M"}
        },
        {
            "label": "Raid the butcher's",
            "description": "Sausages call to you.",
            "success": "You eat forty sausages and leave the exact money on the counter. The butcher thinks it's a miracle.",
            "failure": "You wake up inside the butcher's freezer, wearing a string of sausages like a scarf. The butcher is very understanding, for a price.",
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"money": "-M", "health": "-S"}
        },
        {
            "label": "Chase cars down the high street",
            "description": "Every one of them. Especially the bin lorry.",
            "success": "You catch the bin lorry. You have no idea what to do with it. The bin men give you a biscuit.",
            "failure": "The bin lorry wins. You spend the next day picking tea bags out of your fur.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": "-L", "stress": "+S"}
        },
        {
            "label": "Curl up by the fire",
            "description": "Even wolves need a cosy night in.",
            "success": "You sleep in front of the fire like a giant hairy dog. It's the best night's sleep you've had in months.",
            "failure": "You shed so much that the sofa now has its own beard.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "health": "+S"}
        }
    ]
}
