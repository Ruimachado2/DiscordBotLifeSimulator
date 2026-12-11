# The Rescue Centre

EVENT = {
    "id": "pet_rescue_centre",
    "conditions": {"pets": {"max": 1}},
    "weight": 0.6,
    "title": "The Rescue Centre",
    "description": (
        "You pop into the animal rescue centre 'just to look'. This is a "
        "lie, and everyone in the building knows it.\n\n"
        "A three-legged dog is wagging so hard it keeps falling over. A "
        "cat is staring at you with open contempt. In the corner, a "
        "tortoise called Professor Shellington is eating a strawberry "
        "very slowly."
    ),
    "options": [
        {
            "label": "Adopt the wobbly dog",
            "description": "Three legs. Infinite enthusiasm.",
            "success": "The dog, Tripod, follows you everywhere and greets you every morning like you've been away at war.",
            "failure": "Tripod is lovely but has opinions about postmen. You now know every postman in the area by name. They know you.",
            "checks": {"happiness": 1, "health": 1},
            "effects": {"happiness": "+L", "money": "-S", "stress": "-S"},
            "sets": {"pets": "+1"},
            "failure_sets": {"pets": "+1"}
        },
        {
            "label": "Win over the hostile cat",
            "description": "It doesn't want you. That's why you want it.",
            "success": "After a week of silent judgement, the cat falls asleep on your chest. You may never move again.",
            "failure": "The cat moves in and treats you as staff. Your hand is covered in tiny scratches. You're very happy.",
            "checks": {"social": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-M", "money": "-S"},
            "sets": {"pets": "+1"},
            "failure_sets": {"pets": "+1"}
        },
        {
            "label": "Adopt the tortoise",
            "description": "Professor Shellington will outlive you.",
            "success": "The Professor settles in beautifully. Life slows down in the best possible way.",
            "failure": "The Professor escapes on day one. You find him four days later, eleven metres away, looking smug.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "money": "-XS"},
            "sets": {"pets": "+1"},
            "failure_sets": {"pets": "+1"}
        },
        {
            "label": "Just volunteer",
            "description": "Walk the dogs, keep your house fur-free.",
            "success": "You walk a dozen dogs every Saturday and make lots of friends, some of them human.",
            "failure": "Twelve dogs see a squirrel at once. You travel quite far, mostly on your front.",
            "checks": {"health": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"}
        }
    ]
}
