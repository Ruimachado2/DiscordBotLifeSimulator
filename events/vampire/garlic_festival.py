# The Garlic Festival

EVENT = {
    "id": "vamp_garlic_festival",
    "forms": ["vampire"],
    "weight": 1.5,
    "weight_grows": 0.5,
    "no_tokens": True,
    "title": "The Garlic Festival",
    "description": (
        "The town has announced its first ever Garlic Festival. Suspiciously, "
        "it's being held right outside your house. There's a garlic bread "
        "eating contest, a garlic queen and a man selling garlic ice "
        "cream.\n\n"
        "The organiser keeps looking at your windows and checking a "
        "photograph."
    ),
    "options": [
        {
            "label": "Hold your breath and attend",
            "description": "Act natural. Don't breathe.",
            "success": "You make it through the whole festival without breathing once. Being undead has its perks. You even win a raffle.",
            "failure": "You breathe in at the garlic bread stall and come out in hives the size of saucers. People notice.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"health": "-S", "social": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Inhaled the Garlic Festival's prize-winning garlic bread and simply crumbled"
        },
        {
            "label": "Sabotage it with onions",
            "description": "Swap every garlic bulb for a shallot.",
            "success": "Nobody can tell the difference. The festival is a flop and is quietly renamed 'Onion Day'.",
            "failure": "You're caught carrying four sacks of shallots at 3am. The organiser takes your photo. It doesn't come out.",
            "checks": {"intelligence": 1},
            "effects": {"health": "-S", "stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": "-L", "stress": "+M"}
        },
        {
            "label": "Hide in your coffin all weekend",
            "description": "Lid down, earplugs in.",
            "success": "You sleep through the whole thing. When you emerge, the festival has gone and someone has left you a garlic-free cake.",
            "failure": "Somebody pushes leaflets through the air holes of your coffin. Garlic-scented leaflets.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"health": "-S", "stress": "-S"},
            "failure_effects": {"health": "-M"}
        },
        {
            "label": "Become the Garlic Queen",
            "description": "Hide in plain sight. Wear the crown.",
            "success": "In a stunning twist, you win the crown, give a gracious speech and nobody ever suspects a thing.",
            "failure": "The crown is made of garlic. Of course it is.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"health": "-S", "social": "+L", "happiness": "+L"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Crowned Garlic Queen, then dissolved on stage during the acceptance speech"
        }
    ]
}
