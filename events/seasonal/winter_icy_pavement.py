# The Icy Pavement

EVENT = {
    "id": "season_winter_icy_pavement",
    "season": "winter",
    "weight": 2,
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Icy Pavement",
    "description": (
        "The pavement outside your house has become a perfect sheet of ice. Three people have already gone past on their backs and one gentleman is now travelling horizontally with great dignity.\n\n"
        "The council gritter has not been seen since Tuesday. You have a bag of cat litter, a kettle and a plan."
    ),
    "options": [
        {
            "label": "Grit it yourself",
            "description": "Cat litter, salt and elbow grease.",
            "critical_success": "Your pavement is the safest in town. The street holds a small ceremony and a milkman salutes you.",
            "success": "You clear a neat path. Neighbours thank you with biscuits and a very firm handshake.",
            "mild_success": "You clear most of it. One patch remains, which is now known as 'the rink'.",
            "mild_failure": "You run out of grit halfway and are left with a half-safe pavement and a sore back.",
            "failure": "You slip, drop the bag and cover yourself in salt. You are now a pretzel.",
            "critical_failure": "You slip so spectacularly that you slide the full length of the street and into a hedge. The hedge is fine.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"social": "+M", "happiness": "+S", "fitness": "+XS"},
        },
        {
            "label": "Pour the kettle",
            "description": "A bit of science.",
            "critical_success": "The ice melts and doesn't re-freeze, and you pour a second kettle for the cat. You are a minor local genius.",
            "success": "The ice melts in a satisfying puff of steam. You win this round with some pride.",
            "mild_success": "The ice melts, then refreezes slightly. Better than before, at least.",
            "mild_failure": "The water refreezes in a thick glaze. The pavement is now worse than before.",
            "failure": "You create a skating rink of your very own. A child asks to borrow it.",
            "critical_failure": "Your path is now a competition-standard rink. A man on skates asks if it's yours.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Stay in and wait for the thaw",
            "description": "Tea, a blanket and a book.",
            "critical_success": "You spend a day in perfect cosiness and the thaw arrives right after your third biscuit. A lovely little life.",
            "success": "A quiet day in by the radiator is the best medicine. You feel properly rested.",
            "mild_success": "You are a bit bored, but warm. The thaw comes late in the afternoon.",
            "mild_failure": "You run out of milk and have to drink black tea, like an animal.",
            "failure": "Your delivery cannot get through and you eat toast for a day and a half.",
            "critical_failure": "You are stuck in with your own thoughts for three days. They are not good company.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Skate to the shops",
            "description": "Make the best of it.",
            "critical_success": "You glide to the shop in four minutes, pick up everything on your list and glide home with a baguette. People film it.",
            "success": "You get to the shops faster than usual and enjoy yourself immensely.",
            "mild_success": "You wobble the whole way, but arrive in one piece with milk.",
            "mild_failure": "You make it to the shop but your eggs do not make it home.",
            "failure": "You slide past the shop and into the next street, where you are given a cup of tea out of pity.",
            "critical_failure": "You slide into a bus stop, a bin and a pensioner, in that order. Everyone is fine, but you owe an apology.",
            "checks": {"fitness": 1, "happiness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
        },
    ],
}
