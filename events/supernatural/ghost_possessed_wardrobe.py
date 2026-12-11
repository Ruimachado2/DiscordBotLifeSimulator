# The Wardrobe With Opinions

EVENT = {
    "id": "ghost_possessed_wardrobe",
    "min_age": 16,
    "max_age": 100,
    "title": "The Wardrobe With Opinions",
    "description": (
        "Your wardrobe is possessed by the spirit of a fashion critic who "
        "died in 1963. Every morning when you open it, a disembodied voice "
        "sighs \"oh, darling, no\".\n\n"
        "Today it has locked itself and refuses to release any clothes until "
        "you \"make better choices\". You are in your pyjamas and have to "
        "leave in ten minutes."
    ),
    "options": [
        {
            "label": "Let the ghost pick your outfit",
            "description": "Total surrender to the spirit of style.",
            "success": "The ghost dresses you in a velvet suit and a cape. You look absolutely incredible. Strangers applaud in the street and someone asks for your tailor.",
            "failure": "The ghost has not updated its taste since 1963. You spend the day in a ruffled shirt, a top hat and spats, and a pigeon tries to nest in your hat.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": 10, "happiness": 6}
        },
        {
            "label": "Go out in your pyjamas",
            "description": "Confidence is the best outfit.",
            "success": "You stride out in dinosaur pyjamas with total confidence. By lunchtime, three people have asked where you got them. You've started a trend.",
            "failure": "It starts raining. Then it starts hailing. Your dinosaur pyjamas are soaked, soggy and somehow also shrinking. The wardrobe laughs for an hour.",
            "checks": {"stress": -1, "social": 1},
            "effects": {"happiness": 8, "stress": -5}
        },
        {
            "label": "Argue with the wardrobe",
            "description": "Debate fashion with a dead critic.",
            "success": "You make a passionate case for comfortable trainers. The ghost is moved to tears (which drip out of the keyhole) and agrees to a compromise.",
            "failure": "The ghost has fifty years of practice being rude about clothes. It devastates you with a single comment about your favourite jumper. You'll never wear it again.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": 6, "happiness": 5, "stress": -4}
        },
        {
            "label": "Buy a new, unhaunted wardrobe",
            "description": "Flat-pack freedom.",
            "success": "You build a new wardrobe with only two leftover screws. The old ghost moves into the neighbour's chest of drawers, and you can hear it criticising them through the wall.",
            "failure": "You spend six hours building it and it collapses into a pile of boards. Then the boards start sighing \"oh, darling, no\". The ghost has followed you.",
            "checks": {"money": 1, "intelligence": 1},
            "effects": {"stress": -10, "happiness": 4, "money": -20}
        }
    ]
}
