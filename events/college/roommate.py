# The Roommate From Hell

EVENT = {
    "id": "roommate",
    "stages": ["young_adult"],
    "title": "The Roommate From Hell",
    "description": (
        "Your new roommate throws parties every night, eats your food "
        "and leaves dirty dishes in the sink for a week. Last night "
        "someone you've never met was asleep in your bed.\n\n"
        "This can't go on."
    ),
    "options": [
        {
            "label": "Talk it out",
            "description": "Sit down and set some ground rules.",
            "success": "Your roommate apologises. You even become friends.",
            "failure": "They nod along and change absolutely nothing.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-M"}
        },
        {
            "label": "Complain to the housing office",
            "description": "Let the professionals deal with it.",
            "success": "The housing office gives your roommate a final warning. Peace at last.",
            "failure": "The paperwork takes months, and your roommate finds out you complained.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+XS"}
        },
        {
            "label": "Join the parties",
            "description": "If you can't beat them...",
            "success": "You become the most popular person in the building.",
            "failure": "You fall behind on coursework and feel terrible every morning.",
            "checks": {"social": 1, "health": 1},
            "effects": {"social": "+L", "happiness": "+M"}
        },
        {
            "label": "Move out",
            "description": "Find a place of your own.",
            "success": "Your new flat is small but quiet. You finally sleep.",
            "failure": "You lose your deposit and the new place has mould.",
            "conditions": {"money": {"min": 30}},
            "checks": {"money": 1},
            "effects": {"stress": "-L", "happiness": "+S", "money": "-S"}
        }
    ]
}
