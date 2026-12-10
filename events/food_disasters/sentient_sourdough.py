# The Starter Has Started

EVENT = {
    "id": "food_sentient_sourdough",
    "min_age": 16,
    "max_age": 100,
    "title": "The Starter Has Started",
    "description": (
        "You've been feeding a sourdough starter in a jar for three weeks. "
        "This morning it burped, formed a small face and said, very "
        "clearly, \"More flour, peasant.\"\n\n"
        "It has already escaped the jar and is now roughly the size of a "
        "labrador."
    ),
    "options": [
        {
            "label": "Bake it immediately",
            "description": "Strike while the oven is hot.",
            "success": "You wrestle it into the oven. The result is the finest loaf ever baked. It is still muttering, but very quietly, and it tastes incredible.",
            "failure": "The starter rises out of the oven, through the ceiling and into your neighbour's bathroom. They are not pleased. Neither is the starter.",
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"health": 8, "happiness": 8}
        },
        {
            "label": "Adopt it as family",
            "description": "Give it a name. Maybe Doughreen.",
            "success": "Doughreen becomes a gentle, supportive presence in your life. It gives warm hugs and always smells lovely.",
            "failure": "Doughreen hits its teenage phase overnight, slams the fridge door and eats your entire cupboard out of spite.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"happiness": 10, "stress": -6}
        },
        {
            "label": "Enter it in a talent show",
            "description": "A talking bread? That's a winner.",
            "success": "The starter sings a moving ballad about yeast. The judges weep. You take home first prize and a lifetime supply of butter.",
            "failure": "The starter gets stage fright and just sits there being dough. The audience boos. Someone throws a bread roll at it, which it eats.",
            "checks": {"social": 1},
            "effects": {"money": 10, "social": 8}
        },
        {
            "label": "Flee the kitchen",
            "description": "Lock the door. Order takeaway forever.",
            "success": "You seal the kitchen and live happily on takeaway. Sometimes you hear it singing in there. It seems content.",
            "failure": "It slides under the door. You wake up at 3 a.m. with the starter sitting on your chest, whispering about gluten.",
            "checks": {"stress": -1},
            "effects": {"stress": -8, "happiness": 3}
        }
    ]
}
