# Brains or Broccoli

EVENT = {
    "id": "zombie_brains",
    "forms": ["zombie"],
    "weight": 2,
    "title": "Brains or Broccoli",
    "description": (
        "Being a zombie is going surprisingly well. You don't get tired, "
        "you don't get stressed, and you've saved a fortune on heating.\n\n"
        "The trouble is the craving. You're at a dinner party and your "
        "neighbour is explaining cryptocurrency. You keep staring at his "
        "head."
    ),
    "options": [
        {
            "label": "Fill up on broccoli",
            "description": "It looks a bit like a brain. Close enough.",
            "success": "Three heads of broccoli later, the craving passes. You feel healthier than you have since you died.",
            "failure": "Broccoli is not brains. You eat the neighbour's toupee instead. He doesn't notice for an hour.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "easy",
            "effects": {"health": "+S"},
            "failure_effects": {"social": "-M"}
        },
        {
            "label": "Order a brain-shaped jelly",
            "description": "Dessert can be raspberry.",
            "success": "The jelly is a triumph. Everyone wants the recipe. Your craving is gone and you're the hero of the party.",
            "failure": "The jelly wobbles in a way that reminds you of a real brain. You growl. Everyone leaves.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"social": "-M", "happiness": "-S"}
        },
        {
            "label": "Explain that you're a zombie",
            "description": "Honesty is the best policy.",
            "success": "It turns out half the party are zombies too. You swap tips on keeping your ears attached.",
            "failure": "Everyone screams. Someone hits you with a garlic baguette, which doesn't work on zombies but still hurts.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": "-M", "social": "-M"}
        },
        {
            "label": "Sew yourself back together first",
            "description": "Your arm's been loose all evening.",
            "success": "A few neat stitches and you're good as new. Well, good as dead, but tidier.",
            "failure": "You sew your sleeve to your arm. And your arm to the tablecloth.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"health": "+M"},
            "failure_effects": {"happiness": "-S"}
        }
    ]
}
