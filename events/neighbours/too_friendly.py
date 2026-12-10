# The Very Nice Neighbour

EVENT = {
    "id": "neighbour_too_friendly",
    "min_age": 16,
    "max_age": 100,
    "title": "The Very Nice Neighbour",
    "description": (
        "A new neighbour called Barnaby moves in next door. He brings you a "
        "casserole every single day, knows your birthday, and waves at you "
        "from the window at all hours.\n\n"
        "He is unusually tall, wears a long trench coat in all weather, and "
        "you are increasingly sure he is three children standing on each "
        "other's shoulders."
    ),
    "options": [
        {
            "label": "Confront him directly",
            "description": "\"Barnaby. How many of you are there?\"",
            "success": "There is a long pause. Then the coat whispers \"three\". You agree to keep their secret in exchange for unlimited casseroles.",
            "failure": "Barnaby is just a very tall, very nice man. He is deeply hurt. The casseroles stop. You miss them terribly.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": 8, "health": 6}
        },
        {
            "label": "Out-nice him",
            "description": "Bake back. Wave harder.",
            "success": "You start a friendly kindness war. Soon the whole street is swapping cakes and compliments. It's the nicest road in the country.",
            "failure": "Barnaby responds to your muffins with a hand-knitted jumper with your face on it. Then a portrait. Then a statue. You cannot keep up.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": 12, "happiness": 6}
        },
        {
            "label": "Investigate at night",
            "description": "Binoculars. Notebook. Dark clothing.",
            "success": "You catch Barnaby at 2 a.m. splitting into three children who immediately start a pillow fight. Mystery solved. You sleep like a baby.",
            "failure": "You fall into Barnaby's pond. Barnaby, all three of him, fishes you out, wraps you in a towel and gives you a casserole.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"intelligence": 6, "stress": -8}
        },
        {
            "label": "Just enjoy the casseroles",
            "description": "Free food is free food.",
            "success": "You stop asking questions and eat like royalty. Your fridge has never been fuller and your heart never warmer.",
            "failure": "The casseroles keep coming. Eleven a day. You have run out of fridge, freezer and cupboard space. You are now storing them in the bath.",
            "checks": {"stress": -1},
            "effects": {"health": 6, "happiness": 6, "stress": -4}
        }
    ]
}
