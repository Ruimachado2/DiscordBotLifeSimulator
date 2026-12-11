# Great-Aunt Mildred's Trifle

EVENT = {
    "id": "food_cursed_trifle",
    "min_age": 16,
    "max_age": 100,
    "title": "Great-Aunt Mildred's Trifle",
    "description": (
        "Clearing out the attic, you find Great-Aunt Mildred's trifle recipe, "
        "written in purple ink on an envelope marked \"DO NOT MAKE\". "
        "Step four says \"Add custard while chanting.\"\n\n"
        "You have a family gathering tomorrow and absolutely nothing to bring."
    ),
    "options": [
        {
            "label": "Follow it exactly",
            "description": "Chanting and all. Respect tradition.",
            "success": "The trifle glows faintly and tastes like a warm hug from someone who loves you. The whole family cries. Aunt Pam asks for the recipe. You say no.",
            "failure": "The moment the custard goes in, it starts raining frogs. Only indoors. Only on you. The frogs seem as confused as everyone else.",
            "checks": {"happiness": 1, "intelligence": 1},
            "effects": {"happiness": 12, "social": 8}
        },
        {
            "label": "Skip the chanting",
            "description": "How important can one step be?",
            "success": "It's just a perfectly normal, delicious trifle. Turns out the chanting was Mildred being dramatic.",
            "failure": "The trifle is fine, but every spoon you own now hums the chant on its own. Forever. Including at funerals.",
            "checks": {"stress": -1},
            "effects": {"happiness": 6, "stress": -6}
        },
        {
            "label": "Improve the recipe",
            "description": "Add a modern twist. Maybe chilli.",
            "success": "Your bold reinvention wins over the family. Somewhere, you're fairly sure, Mildred is clapping.",
            "failure": "Mildred's ghost appears in the kitchen, tastes it, and says \"No.\" She then haunts your oven, which now only heats up to 'disappointed'.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": 6, "happiness": 8, "social": 4}
        },
        {
            "label": "Buy one and lie",
            "description": "Peel off the supermarket label. Nobody will know.",
            "success": "Everyone compliments your 'family recipe'. You accept with a modest smile. Your secret is safe.",
            "failure": "Grandad finds the price sticker stuck to the bottom of the bowl and reads it out loud. Slowly. To everyone.",
            "checks": {"social": 1, "money": 1},
            "effects": {"social": 6, "stress": -5, "money": -6}
        }
    ]
}
