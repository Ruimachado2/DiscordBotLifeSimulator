# Hunters at the Door

EVENT = {
    "id": "vamp_hunters_door",
    "forms": ["vampire"],
    "weight": 1.5,
    "weight_grows": 0.5,
    "no_tokens": True,
    "title": "Hunters at the Door",
    "description": (
        "Three people in long leather coats are standing on your doorstep. "
        "One has a crossbow. One has a bag of garlic. One has a "
        "clipboard.\n\n"
        "'Evening,' says the one with the clipboard. 'We're from the "
        "Vampire Hunters' Guild. Got a minute?'"
    ),
    "options": [
        {
            "label": "Pretend you're selling double glazing",
            "description": "Nobody suspects a salesperson.",
            "success": "You talk about window frames for so long that the hunters flee. They will never return to this street.",
            "failure": "They see right through it. You don't have a reflection in your own window.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"health": "-S", "stress": "-M"},
            "failure_effects": {"health": "-L", "stress": "+M"}
        },
        {
            "label": "Turn into a bat and fly away",
            "description": "Flap for your life.",
            "success": "You flap off into the night. The hunter with the crossbow misses, then hits the clipboard guy in the hat.",
            "failure": "You turn into a bat but forget how to fly. You hop away very slowly. They follow at a walking pace.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"health": "-S", "happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Staked on their own doorstep by the Vampire Hunters' Guild, mid-flap"
        },
        {
            "label": "Invite them in for tea",
            "description": "Keep your friends close and your hunters closer.",
            "success": "Over tea and biscuits, they realise you're quite nice. They cross you off the list. For now.",
            "failure": "The tea is a trap. Theirs, not yours. There was garlic in the biscuits.",
            "checks": {"social": 1},
            "effects": {"health": "-S", "social": "+M", "stress": "-S"},
            "failure_effects": {"health": "-XL", "happiness": "-M"},
            "deadly": "Invited the vampire hunters in for tea. They brought the stake"
        },
        {
            "label": "Move to another country",
            "description": "Pack the coffin. Book a night flight.",
            "success": "You start a new life somewhere foggy. The hunters lose your trail. It costs a fortune.",
            "failure": "They're on the same flight. Two rows behind. They wave.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"money": "-L", "stress": "-S"},
            "failure_effects": {"health": "-M", "stress": "+M"}
        }
    ]
}
