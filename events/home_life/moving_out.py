# Flying the Nest
# Once you're an adult, your parents start hinting. Moving out means
# paying rent every day from now on.

EVENT = {
    "id": "home_moving_out",
    "min_age": 18,
    "max_age": 40,
    "conditions": {"living": "parents"},
    "weight": 4,
    "title": "Flying the Nest",
    "description": (
        "You come home to find your bedroom has been turned into a "
        "home gym. Your bed is now in the garden shed. Your dad has "
        "left a newspaper on the kitchen table with flat adverts "
        "circled in red and the words \"NO PRESSURE\" written on top.\n\n"
        "From now on, wherever you live, someone has to pay rent."
    ),
    "options": [
        {
            "label": "Get a place of your own",
            "description": "Freedom! Expensive, expensive freedom.",
            "success": "Your new flat is tiny, but it's YOURS. You eat cereal for dinner on the floor and it's glorious.",
            "failure": "The flat has a resident pigeon that came with the lease. It pays no rent and has more rights than you.",
            "checks": {"money": 1, "intelligence": 1},
            "effects": {"happiness": 12, "money": -40, "stress": 5},
            "sets": {"living": "own_place"},
            "failure_sets": {"living": "own_place"}
        },
        {
            "label": "Move in with flatmates",
            "description": "Cheaper rent, more chaos.",
            "success": "Your flatmates are a retired clown, a nervous wizard and a very tidy ferret owner. It's perfect.",
            "failure": "One flatmate labels every single item in the fridge, including the light bulb.",
            "checks": {"social": 1},
            "effects": {"social": 10, "happiness": 6, "money": -15},
            "sets": {"living": "shared"},
            "failure_sets": {"living": "shared"}
        },
        {
            "label": "Move into the shed",
            "description": "Technically you've moved out.",
            "success": "You fit the shed with fairy lights and a beanbag. Your parents admit it looks better than the house.",
            "failure": "A family of hedgehogs disputes your claim to the shed. They have the numbers.",
            "checks": {"happiness": 1},
            "effects": {"money": 5, "happiness": 4, "social": -4}
        },
        {
            "label": "Refuse to leave",
            "description": "Chain yourself to the fridge.",
            "success": "Your parents give up. You may stay, as long as you never touch the thermostat again.",
            "failure": "Your parents change the locks and leave your stuff on the lawn with a \"FREE\" sign. Your neighbour takes your bed.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": -5, "money": 5},
            "failure_effects": {"happiness": -8, "money": -10},
            "failure_sets": {"living": "shared"}
        }
    ]
}
