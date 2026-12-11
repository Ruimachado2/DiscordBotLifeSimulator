# Moonrise at the Garden Centre

EVENT = {
    "id": "wolf_garden_centre",
    "forms": ["werewolf"],
    "no_vote": True,
    "weight": 2,
    "title": "Moonrise at the Garden Centre",
    "description": (
        "You lost track of the date. It's a full moon, and you are in a "
        "garden centre, between the gnomes and the water features, "
        "already very hairy.\n\n"
        "A pensioner with a trolley of begonias is staring at you. Nobody "
        "gets a vote. The wolf decides."
    ),
    "options": [
        {
            "label": "Pretend to be a garden statue",
            "description": "Very, very still.",
            "success": "A customer buys you for the price of a large ornamental wolf. You escape from their patio at dawn with £90 in your fur.",
            "failure": "A child tries to climb you. You sneeze. The garden centre is evacuated.",
            "checks": {"stress": -1, "health": 1},
            "effects": {"money": "+S", "stress": "-S"},
            "failure_effects": {"social": "-M", "stress": "+S"}
        },
        {
            "label": "Dig up the display beds",
            "description": "The soil smells amazing.",
            "success": "You dig up a buried time capsule from 1974. The local news is thrilled. Nobody notices you're a wolf.",
            "failure": "You dig up every tulip bulb in the place. The bill arrives the next day, addressed to 'the dog'.",
            "checks": {"health": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"money": "-M"}
        },
        {
            "label": "Help the pensioner with her begonias",
            "description": "A good wolf is a helpful wolf.",
            "success": "She is delighted. She gives you a scratch behind the ears and invites you to her bridge club.",
            "failure": "She hits you with a begonia and calls you 'a very naughty doggy'. She's not wrong.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "happiness": "+S"}
        },
        {
            "label": "Howl at the water feature",
            "description": "Your reflection is challenging you.",
            "success": "You win the staring contest with your reflection. You feel magnificent.",
            "failure": "You fall into the koi pond. The koi are not impressed. Neither are the staff.",
            "checks": {"happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": "-M", "happiness": "-S"}
        }
    ]
}
