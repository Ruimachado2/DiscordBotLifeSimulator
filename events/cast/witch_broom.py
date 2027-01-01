# A witch who likes the character.

EVENT = {
    "id": "cast_witch_broom",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"form": "human", "cast": {"witch": {"min": 2}}, "flags": ["-witch_powers"]},
    "weight": 2,
    "title": "Room on the Broom",
    "description": (
        "{witch} pulls up outside on her broom and pats the space behind her. "
        "'Come on,' she says. 'I've got the evening off and a flask.'\n\n"
        "There is no seat belt. There is barely a broom."
    ),
    "options": [
        {
            "label": "Hop on",
            "description": "Hold tight to the bristles.",
            "critical_success": "You loop the church spire, race forty geese and land at sunset. It's the best evening of your life.",
            "success": "A wonderful flight. Your town looks very small and quite pleased with itself.",
            "mild_success": "Lovely, apart from the fly you swallowed.",
            "mild_failure": "You're sick over the leisure centre. She pretends not to notice.",
            "failure": "You slip off over the duck pond. It breaks your fall, mostly.",
            "critical_failure": "You grab the wrong end, go into a spin and part company with the broom well above the church spire. The broom lands perfectly.",
            "checks": {"health": 1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": "-M"},
            "sets": {"cast": {"witch": "+1"}},
            "deadly": "Fell off a witch's broom above the church",
        },
        {
            "label": "Just share the flask",
            "description": "Feet firmly on the ground.",
            "critical_success": "The flask is full of something that tastes of every good birthday. You sleep for ten hours and wake up new.",
            "success": "Nettle tea and gossip. She knows everything about everyone.",
            "mild_success": "It's mostly pondweed, but the company's good.",
            "mild_failure": "It's very strong. You spend the evening explaining yourself to a gate.",
            "failure": "You say you prefer coffee. The evening cools.",
            "critical_failure": "It was her flask for work, not her flask for guests. You're green until Tuesday.",
            "checks": {"social": 1},
            "effects": {"health": "+S", "social": "+S"},
            "failure_effects": {"health": "-S"},
            "sets": {"cast": {"witch": "+1"}},
        },
        {
            "label": "Say you're busy",
            "description": "You have a very important sit-down planned.",
            "critical_success": "She understands completely, and leaves you a cake that never goes stale.",
            "success": "She shrugs and says another time. You have a peaceful night.",
            "mild_success": "She's a bit put out, but the sit-down is excellent.",
            "mild_failure": "She waits outside for an hour in case you change your mind.",
            "failure": "She takes the neighbour instead, and you hear about it for days.",
            "critical_failure": "She takes it very hard. It rains on your house, and only your house, all week.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "failure_sets": {"cast": {"witch": "-1"}},
        },
    ],
}
