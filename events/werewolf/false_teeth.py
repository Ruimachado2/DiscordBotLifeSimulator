# An elderly werewolf has a dentistry problem.

EVENT = {
    "id": "werewolf_false_teeth",
    "title": "Howling With False Teeth",
    "description": "The moon is up, you badly want to howl, and your teeth are in a glass by the bed.",
    "stages": ["senior"],
    "forms": ["werewolf"],
    "weight": 3,
    "conditions": {},
    "options": [
        {
            "label": "Put them in and howl",
            "description": "Do it properly.",
            "critical_failure": "They fly out and bite the postman on their own.",
            "failure": "They shoot into a hedge. You search until dawn.",
            "mild_failure": "You howl with a whistle in it.",
            "mild_success": "A respectable howl. They stay in, mostly.",
            "success": "A magnificent howl. The young wolves are in awe.",
            "critical_success": "Every dog for miles replies. You're still the best howler.",
            "checks": {
                "health": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Chew with your gums",
            "key": "gum_something_menacingly",
            "description": "A slipper will do.",
            "critical_failure": "The slipper wins.",
            "failure": "You nod off with it in your mouth and wake with a sore neck.",
            "mild_failure": "It's not very menacing.",
            "mild_success": "It's a nice way to spend the evening.",
            "success": "Deeply satisfying. Who needs teeth?",
            "critical_success": "You gum your way through to the finest night's sleep in years.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
                "health": "+S",
            },
            "failure_effects": {
                "stress": 15,
            },
        },
    ],
}
