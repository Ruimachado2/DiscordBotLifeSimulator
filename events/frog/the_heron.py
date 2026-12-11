# The Heron

EVENT = {
    "id": "frog_heron",
    "forms": ["frog"],
    "weight": 0.8,
    "title": "The Heron",
    "description": (
        "A long shadow falls across the pond. You look up. A heron is "
        "standing very still at the edge of the water, looking down at "
        "you with great interest.\n\n"
        "It is the tallest thing you have ever seen. It is licking its "
        "beak. Herons can't lick their beaks. This one is managing."
    ),
    "options": [
        {
            "label": "Dive to the bottom of the pond",
            "description": "Deep and dark and safe.",
            "success": "You hide in the mud for an hour. When you come up, the heron has gone off to bother some goldfish.",
            "failure": "The bottom of the pond is only four inches deep. It's a garden pond.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-L"}
        },
        {
            "label": "Explain that you're actually a person",
            "description": "Surely it will understand.",
            "success": "The heron tilts its head, considers this, and leaves. It doesn't want the paperwork.",
            "failure": "It hears 'ribbit ribbit ribbit'. It hears 'lunch'.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Eaten by a heron while explaining they were really a person"
        },
        {
            "label": "Play dead",
            "description": "Belly up. Very convincing.",
            "success": "The heron prods you, decides you're past your best, and wanders off.",
            "failure": "The heron likes its frogs well-aged.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Played dead in front of a heron. The heron did not mind"
        },
        {
            "label": "Fight the heron",
            "description": "You've got this. Somehow.",
            "success": "You leap up and lick it right in the eye. It is so disgusted it flies to another county.",
            "failure": "You leap up. The heron opens its beak. This was always going to happen.",
            "checks": {"health": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Bravely took on a heron. The heron won"
        }
    ]
}
