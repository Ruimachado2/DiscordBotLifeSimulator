# Best in Show

EVENT = {
    "id": "pet_best_in_show",
    "conditions": {"pets": {"min": 1}},
    "title": "Best in Show",
    "description": (
        "The village pet show is this weekend. The prize is a rosette, a "
        "year's supply of pet food and eternal bragging rights.\n\n"
        "Last year's winner, a poodle called Duchess, has won six years "
        "in a row. Her owner has been seen practising acceptance speeches "
        "in the café."
    ),
    "options": [
        {
            "label": "Train hard for weeks",
            "description": "Agility course in the back garden.",
            "success": "Your pet clears every jump and bows at the end. Duchess's owner faints. You win.",
            "failure": "Your pet does the course perfectly, then does it again, in reverse, eating the judges' sandwiches.",
            "checks": {"health": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "money": "+S", "stress": "+S"}
        },
        {
            "label": "Fancy costume",
            "description": "A tiny tuxedo. A tiny top hat.",
            "success": "Your pet wins 'Best Dressed' and the hearts of everyone in the village. The photo is on the parish newsletter.",
            "failure": "Your pet eats the top hat. It squeaks again.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"money": "-XS", "happiness": "+M", "social": "+M"}
        },
        {
            "label": "Spy on Duchess",
            "description": "Know your enemy.",
            "success": "You discover Duchess's secret: she hates bagpipes. A friend plays bagpipes during her round. You win by default.",
            "failure": "Duchess's owner catches you in the hedge. You are banned from the show and the café.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"social": "-M", "happiness": "-S"}
        },
        {
            "label": "Just enjoy the day",
            "description": "It's about the taking part.",
            "success": "You don't win, but your pet makes a dozen friends and you eat a lot of cake. A lovely day.",
            "failure": "Duchess wins again. Her owner's speech lasts forty minutes.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"}
        }
    ]
}
