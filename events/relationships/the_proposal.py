# The Proposal

EVENT = {
    "id": "rel_proposal",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": "dating"},
    "weight": 1.5,
    "title": "The Proposal",
    "description": (
        "You've been together a while now. You catch yourself looking at "
        "rings in shop windows. Your partner catches you too, and pretends "
        "not to.\n\n"
        "Is it time to pop the question? And if so, how do you top every "
        "proposal video on the internet?"
    ),
    "options": [
        {
            "label": "Hot-air balloon at sunrise",
            "description": "Romantic. Expensive. Windy.",
            "success": "The sun rises, you kneel, they say yes, and a flock of geese flies past in a heart shape. Probably a coincidence.",
            "failure": "The balloon drifts into the next county. You propose in a field to a confused farmer. Your partner says 'maybe later'.",
            "checks": {"happiness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"money": "-M", "happiness": "+L", "stress": "-S"},
            "sets": {"partner": "married"},
            "followup": {"event": "rel_wedding_day", "in_days": 5}
        },
        {
            "label": "Ring in a slice of cake",
            "description": "A classic for a reason.",
            "success": "They find the ring, scream, and say yes with a mouth full of sponge. Perfect.",
            "failure": "They eat the ring. The proposal moves to the hospital. They say 'ask me again when this is over'.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+M", "money": "-S"},
            "sets": {"partner": "married"},
            "followup": {"event": "rel_wedding_day", "in_days": 5}
        },
        {
            "label": "Organise a flash mob",
            "description": "Forty strangers. One dance. One question.",
            "success": "The flash mob is flawless. A passing news crew films it. They say yes, and the crowd throws confetti.",
            "failure": "Half the flash mob goes to the wrong park. The other half is just you and a man called Malcolm, doing the robot.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "-S", "happiness": "+L", "social": "+M"},
            "sets": {"partner": "married"},
            "followup": {"event": "rel_wedding_day", "in_days": 5}
        },
        {
            "label": "Not yet",
            "description": "There's no rush.",
            "success": "You enjoy things as they are. A week later they bring you breakfast in bed, for no reason at all.",
            "failure": "They saw the ring browser history. They are a little hurt that you're 'not sure'.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+XS"}
        }
    ]
}
