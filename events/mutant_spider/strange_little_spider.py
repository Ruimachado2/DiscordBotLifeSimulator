# A Strange Little Spider
# The start of the mutant spider story. Rare, and happens only once.

EVENT = {
    "id": "spider_bite",
    "sets": {"flags": ["spider_bitten"]},
    "weight": 0.3,
    "once": True,
    "title": "A Strange Little Spider",
    "description": (
        "On a tour of a university genetics lab, you notice one of the "
        "glass tanks has a crack in it. A moment later, something tiny "
        "and glowing blue drops onto your hand and bites.\n\n"
        "It stings. A lot. And the spider has vanished."
    ),
    "options": [
        {
            "label": "Go to the hospital",
            "description": "Better safe than sorry.",
            "success": "The doctors find nothing wrong. Your blood samples, however, keep glowing.",
            "failure": "You wait six hours in A&E and they send you home with a plaster.",
            "checks": {"money": 1},
            "effects": {"health": "+M", "stress": "-XS", "money": "-XS"}
        },
        {
            "label": "Ignore it",
            "description": "It's just a spider bite.",
            "success": "The swelling goes down by evening. You feel oddly energetic.",
            "failure": "You spend the night with a burning fever and strange dreams of webs.",
            "checks": {"health": 1},
            "effects": {"health": "+XS", "stress": "-XS"}
        },
        {
            "label": "Catch the spider",
            "description": "Science demands answers.",
            "success": "You trap it in a cup and the lab staff are very interested in your story.",
            "failure": "It bites you again. Twice.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "+S"}
        },
        {
            "label": "Post about it online",
            "description": "\"Got bit by a glowing spider lol\"",
            "success": "Your post blows up. Everyone wants to know what happens next.",
            "failure": "The lab asks you to delete the post. Their lawyers ask more firmly.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"}
        }
    ]
}
