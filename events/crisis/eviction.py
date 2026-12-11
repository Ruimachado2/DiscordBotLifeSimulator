# Eviction Notice

EVENT = {
    "id": "eviction",
    "conditions": {"money": {"max": 10}, "living": ["shared", "own_place"]},
    "weight": 5,
    "title": "Eviction Notice",
    "description": (
        "A letter is taped to your door. You're months behind on "
        "rent and the landlord has had enough: you have two weeks "
        "to pay up or get out."
    ),
    "options": [
        {
            "label": "Ask family for help",
            "description": "Swallow your pride and call home.",
            "success": "Your family covers the rent, with a long talk about budgeting.",
            "failure": "They help a little, but it isn't enough and things get tense.",
            "conditions": {"social": {"min": 25}},
            "checks": {"social": 1},
            "effects": {"money": "+M", "happiness": "-XS", "stress": "-M"}
        },
        {
            "label": "Move in with a friend",
            "description": "A couch is better than the street.",
            "success": "Your friend welcomes you in. It's cramped but you're safe.",
            "failure": "Living together strains the friendship.",
            "conditions": {"social": {"min": 40}},
            "checks": {"social": 1, "stress": -1},
            "effects": {"money": "+S", "social": "+XS", "happiness": "-XS", "stress": "-S"},
            "sets": {"living": "shared"},
            "failure_sets": {"living": "shared"}
        },
        {
            "label": "Take any job you can find",
            "description": "Double shifts, whatever pays.",
            "success": "You land extra shifts and scrape together the rent just in time.",
            "failure": "You work yourself to exhaustion and still come up short.",
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"money": "+M", "health": "-S", "stress": "+L"},
            "sets": {"income": 5},
            "failure_sets": {"income": 5}
        },
        {
            "label": "Sell your belongings",
            "description": "Console, bike, anything of value.",
            "success": "You raise enough to stay. It hurts, but it's just stuff.",
            "failure": "You get far less than you hoped and lose things you loved.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "-M"}
        },
        {
            "label": "Ignore it and hope for the best",
            "description": "Maybe the landlord is bluffing.",
            "success": "The landlord, distracted by other problems, gives you more time.",
            "failure": "You come home to find the locks changed and your things on the street.",
            "checks": {"social": 1},
            "effects": {"money": "+XS", "stress": "-XS", "happiness": "+XS"}
        }
    ]
}
