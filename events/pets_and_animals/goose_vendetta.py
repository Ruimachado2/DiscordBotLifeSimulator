# The Goose Remembers

EVENT = {
    "id": "pet_goose_vendetta",
    "title": "The Goose Remembers",
    "description": (
        "Last week you accidentally stepped on a bread roll at the park. "
        "A large goose saw it happen. Since then it has followed you to "
        "work, to the shops and, somehow, onto the bus.\n\n"
        "This morning it was sitting on your car bonnet, holding your keys "
        "in its beak and staring directly into your soul."
    ),
    "options": [
        {
            "label": "Offer a peace loaf",
            "description": "A full sourdough. Seeded. The good stuff.",
            "success": "The goose accepts the loaf, drops your keys and gives a single respectful honk. The feud is over. You are now on its Christmas card list.",
            "failure": "The goose takes the loaf AND the keys and waddles into the pond. You watch your car keys sink while it eats your bread in front of you.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"}
        },
        {
            "label": "Challenge it to a duel",
            "description": "Dawn. The park. Bring a second.",
            "success": "You stand your ground and flap your arms majestically. The goose, deeply impressed, bows out. Passers-by applaud.",
            "failure": "The goose's second turns out to be fourteen more geese. You are chased across three postcodes and onto the local news.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"social": "+M", "happiness": "+M", "stress": "+S"},
            "failure_effects": {"health": "-XL", "happiness": "-S"},
            "deadly": "Lost a duel at dawn to a goose"
        },
        {
            "label": "Hire a goose lawyer",
            "description": "Settle this the civilised way.",
            "success": "Your lawyer, a very serious swan named Reginald, negotiates a settlement: you get your keys, the goose gets weekend visitation rights to your garden.",
            "failure": "Reginald switches sides mid-hearing. You now owe the goose damages, paid in crumpets, monthly, for life.",
            "checks": {"money": 1, "intelligence": 1},
            "effects": {"stress": "-M", "intelligence": "+S", "money": "-S"}
        },
        {
            "label": "Move to another town",
            "description": "Start fresh. New name. No geese.",
            "success": "You start a quiet life two towns over. The air is peaceful. Not a feather in sight.",
            "failure": "You open the door of your new flat. The goose is already inside, sitting on your sofa, eating your welcome basket.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L", "happiness": "+S"}
        }
    ]
}
