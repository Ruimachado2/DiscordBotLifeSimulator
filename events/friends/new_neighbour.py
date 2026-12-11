# The New Neighbour

EVENT = {
    "id": "friend_new_neighbour",
    "conditions": {"flags": ["-best_friend"]},
    "title": "The New Neighbour",
    "description": (
        "Someone new has moved in next door. Their removal van contained "
        "forty boxes, a canoe and a life-sized cardboard cut-out of a "
        "famous chef.\n\n"
        "They wave at you over the fence. They seem nice. Slightly odd, "
        "but nice."
    ),
    "options": [
        {
            "label": "Bring round a welcome cake",
            "description": "The classic neighbourly move.",
            "success": "They invite you in. Three hours and two pots of tea later, you've found a best friend for life.",
            "failure": "They are allergic to everything in the cake. They're very gracious about it from the ambulance.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M", "money": "-XS"},
            "sets": {"flags": ["best_friend"]}
        },
        {
            "label": "Ask about the canoe",
            "description": "Nobody has a canoe without a story.",
            "success": "The story is incredible. The next weekend you're paddling down a river together. Friends forever.",
            "failure": "The story lasts four hours and involves a lot of maps. You escape at midnight.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "intelligence": "+S"},
            "sets": {"flags": ["best_friend"]}
        },
        {
            "label": "Help them unpack",
            "description": "Forty boxes won't unpack themselves.",
            "success": "You unpack everything, including the cardboard chef. By the end, you're laughing like old friends.",
            "failure": "You drop the box marked 'GRANDMA'S CHINA'. There is a long silence.",
            "checks": {"health": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M", "health": "-XS"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "sets": {"flags": ["best_friend"]}
        },
        {
            "label": "Keep yourself to yourself",
            "description": "A polite wave is plenty.",
            "success": "You exchange friendly waves for years. It's a perfectly good arrangement.",
            "failure": "They wave so enthusiastically every single morning that you start leaving through the back door.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S"}
        }
    ]
}
