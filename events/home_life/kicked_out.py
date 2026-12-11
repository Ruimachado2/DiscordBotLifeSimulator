# The Last Straw
# A rare teen event: get kicked out and start paying rent early.

EVENT = {
    "id": "home_kicked_out",
    "stages": ["teen"],
    "conditions": {"living": "parents"},
    "weight": 0.4,
    "once": True,
    "title": "The Last Straw",
    "description": (
        "It started with the blue cat. Then the chemistry set in the "
        "bath. Today, the fire brigade returned your mum's car from the "
        "top of a bus shelter.\n\n"
        "Your parents sit you down. \"We love you,\" they say, \"but "
        "you need to pack a bag.\""
    ),
    "options": [
        {
            "label": "Beg for one last chance",
            "description": "Cry. Promise everything. Cry more.",
            "success": "Your tearful speech is so moving that your dad cries too. You can stay, on probation.",
            "failure": "Halfway through your speech, the cat walks in. It is still blue. You're out.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"happiness": "-M", "stress": "+M"},
            "failure_sets": {"living": "shared"}
        },
        {
            "label": "Move in with a friend",
            "description": "Their parents are probably more chill.",
            "success": "Your friend's family takes you in. Their gran teaches you poker and how to make soup.",
            "failure": "Their parents are not chill. You have a curfew of 7 p.m. and must pay rent in chores and coins.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S", "stress": "+S"},
            "sets": {"living": "shared"},
            "failure_sets": {"living": "shared"}
        },
        {
            "label": "Get a job and pay board",
            "description": "Offer your parents rent to stay.",
            "success": "They're so impressed by your maturity that they let you stay AND get a part-time job at the chip shop.",
            "failure": "They accept your money, then kick you out anyway. You now have a job at the chip shop and nowhere to live.",
            "checks": {"intelligence": 1, "health": 1},
            "difficulty": "easy",
            "effects": {"money": "+S", "stress": "+S"},
            "sets": {"income": 3},
            "failure_sets": {"income": 3, "living": "shared"}
        },
        {
            "label": "Build a treehouse in the park",
            "description": "Who needs parents? You have a hammer.",
            "success": "Your treehouse is so impressive the council lets you keep it. You charge squirrels for tours.",
            "failure": "The treehouse collapses in the first breeze. You're homeless AND covered in splinters.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": "+L", "stress": "+XS"},
            "failure_effects": {"health": "-M", "happiness": "-S"},
            "sets": {"living": "shared"},
            "failure_sets": {"living": "shared"}
        }
    ]
}
