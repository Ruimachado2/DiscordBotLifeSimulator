# {pet} Has Learned Doors

EVENT = {
    "id": "pet_opens_doors",
    "conditions": {
        "pets": {
            "min": 1,
        },
    },
    "title": "{pet} Has Learned Doors",
    "description": "{pet} has worked out how handles work. The fridge door, the front door, the door to the cupboard where the good biscuits live. Nothing is private.",
    "options": [
        {
            "label": "Fit child locks",
            "description": "On everything.",
            "critical_success": "The locks work perfectly and you find the back door key you lost years ago.",
            "success": "Order is restored.",
            "mild_success": "{pet} can only manage the cupboards now.",
            "mild_failure": "You can't open the locks either.",
            "failure": "{pet} learns the locks and locks you out of the biscuits.",
            "critical_failure": "You're shut in the pantry until somebody happens by.",
            "effects": {
                "stress": "-M",
                "money": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Teach {pet} to close them too",
            "description": "Manners.",
            "critical_success": "{pet} closes doors, fetches the post and finds a banknote under the mat.",
            "success": "A triumph of training. No more draughts.",
            "mild_success": "{pet} closes one door in three.",
            "mild_failure": "{pet} closes doors only on your fingers.",
            "failure": "{pet} thinks the game is slamming.",
            "critical_failure": "{pet} slams the front door with you outside in your pyjamas.",
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "failure_effects": {
                "health": -15,
                "stress": 15,
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
                "stress": -1,
            },
        },
        {
            "label": "Hide the biscuits somewhere new",
            "description": "Outwit them.",
            "critical_success": "You're so cunning that you discover a forgotten tin of even better ones.",
            "success": "{pet} searches all day and finds nothing.",
            "mild_success": "{pet} finds them, but only eats one.",
            "mild_failure": "{pet} watches you hide them.",
            "failure": "You hide them so well that you can't find them either.",
            "critical_failure": "{pet} finds them and is very sick on the rug.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Accept the new order",
            "description": "It's their house now.",
            "critical_success": "{pet} begins bringing you snacks from the fridge, neatly, on request.",
            "success": "You live happily with no closed doors at all.",
            "mild_success": "It's draughty but friendly.",
            "mild_failure": "Something from the fridge ends up in your bed.",
            "failure": "The heating bill goes through the roof.",
            "critical_failure": "{pet} lets the neighbours' cat in, it lets in another, and they eat your whole week's shopping.",
            "effects": {
                "stress": "-S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": 15,
            },
            "money_lost": {
                "failure": "-S",
                "critical_failure": "-S",
            },
            "difficulty": "easy",
        },
    ],
}
