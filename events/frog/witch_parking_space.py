# The Witch's Parking Space

EVENT = {
    "id": "frog_witch_parking",
    "conditions": {"form": "human"},
    "stages": ["young_adult", "adult", "senior"],
    "weight": 0.12,
    "once": True,
    "title": "The Witch's Parking Space",
    "description": (
        "You've just parked in the last space at the supermarket. As you "
        "get out, an old woman on a broomstick lands right next to you.\n\n"
        "'That,' she says, pointing a gnarled finger, 'is MY space.' There "
        "is a small sign that says 'RESERVED: WITCH'. You hadn't noticed it."
    ),
    "options": [
        {
            "label": "Move the car straight away",
            "description": "Grovel. Apologise. Move.",
            "success": "She softens and gives you a cough sweet. It cures a cold you didn't know you had.",
            "failure": "You move too slowly. She waves her wand. You are now very small, very green and very moist.",
            "checks": {"social": 1, "stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_sets": {"form": "frog"}
        },
        {
            "label": "Argue about the signage",
            "description": "That sign is far too small. Legally.",
            "success": "You win the argument on a technicality. She's so impressed she offers you a job as her lawyer.",
            "failure": "She doesn't care about technicalities. Ribbit.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "money": "+M"},
            "failure_sets": {"form": "frog"}
        },
        {
            "label": "Offer to carry her shopping",
            "description": "Win her over with good manners.",
            "success": "She lets you keep the space and teaches you a spell for finding lost keys. It works every time.",
            "failure": "Her shopping includes live toads. You drop one. She takes it personally.",
            "checks": {"social": 1, "health": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_sets": {"form": "frog"}
        },
        {
            "label": "Drive off immediately",
            "description": "Just leave. Right now.",
            "success": "You screech out of the car park. In the mirror you see her shrug and park in the disabled bay instead.",
            "failure": "The spell catches your car instead. You now own a frog-shaped car. It hops at traffic lights.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"money": "-M", "happiness": "+S"}
        }
    ]
}
