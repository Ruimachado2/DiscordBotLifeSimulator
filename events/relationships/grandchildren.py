# The Grandchildren Are Coming

EVENT = {
    "id": "rel_grandchildren",
    "stages": ["senior"],
    "conditions": {"children": {"min": 1}},
    "weight": 1.5,
    "title": "The Grandchildren Are Coming",
    "description": (
        "Your kids are dropping the grandchildren off for the whole "
        "weekend. 'They're no trouble,' your kids say, already reversing "
        "out of the drive.\n\n"
        "The grandchildren are standing on your doorstep. One is holding a "
        "drum kit. The other is holding a lizard."
    ),
    "options": [
        {
            "label": "Spoil them rotten",
            "description": "Ice cream for breakfast. Bedtime is a suggestion.",
            "success": "The best weekend of their lives. They hand back two sugar-crazed children and you've never felt more loved.",
            "failure": "They're sick on the rollercoaster. Both of them. On you. In matching patterns.",
            "checks": {"happiness": 1},
            "effects": {"money": "-S", "happiness": "+L", "stress": "+S"}
        },
        {
            "label": "Teach them a skill",
            "description": "Fishing, knitting or card tricks.",
            "success": "They master a card trick and perform it for everyone at Sunday lunch. You're credited as 'the magician's teacher'.",
            "failure": "They master the card trick and use it to win your pension in a game of snap.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"money": "-S", "happiness": "+S"}
        },
        {
            "label": "Let the lizard run the household",
            "description": "It seems to have a plan.",
            "success": "The lizard keeps everyone in line with one cold stare. A peaceful weekend. You consider getting your own lizard.",
            "failure": "The lizard escapes into the walls. You hear it at night. It is still there.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"}
        },
        {
            "label": "Join their band",
            "description": "Every drum kit needs a tambourine.",
            "success": "Your band, Old Timer and the Gremlins, plays the street party. You get an encore. The neighbours ask for another.",
            "failure": "The neighbours call the council about the noise. You receive a warning letter addressed to 'the gremlins'.",
            "checks": {"health": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L", "health": "-XS"}
        }
    ]
}
