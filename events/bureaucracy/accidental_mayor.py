# Mayor by Mistake

EVENT = {
    "id": "admin_accidental_mayor",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "weight": 0.5,
    "title": "Mayor by Mistake",
    "description": (
        "You stopped in the village of Little Puddlecombe (population 38) "
        "to ask for directions. Somehow you wrote your name on the wrong "
        "clipboard.\n\n"
        "The next morning, a brass band wakes you up. You have won the "
        "mayoral election with 37 votes. The 38th was the previous mayor, "
        "a goat named Bramble, who is not taking it well."
    ),
    "options": [
        {
            "label": "Declare a village holiday",
            "description": "Your first act: fun, mandatory.",
            "success": (
                "'Puddlecombe Day' is a roaring success. There's a cheese "
                "race, a tug of war and a parade of tractors. The villagers "
                "carve your face into a giant marrow."
            ),
            "failure": (
                "Everyone takes the day off, including the man who runs the "
                "only bridge. The village is cut off for a week and has to "
                "live entirely on jam."
            ),
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+L", "happiness": "+L"}
        },
        {
            "label": "Fix the village finances",
            "description": "The budget is a shoebox of buttons.",
            "success": (
                "You discover the village is secretly sitting on a fortune "
                "in antique buttons. You sell them, fix the roads and "
                "become a beloved financial genius."
            ),
            "failure": (
                "You accidentally spend the entire annual budget on a "
                "single very large bell. It is too heavy to hang. It sits "
                "in the square and the villagers call it 'Your Mistake'."
            ),
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "money": "+S", "stress": "+S"}
        },
        {
            "label": "Make peace with Bramble",
            "description": "Every great leader needs the goat vote.",
            "success": (
                "You share an apple with Bramble and appoint him Deputy "
                "Mayor. The village approves. Bramble turns out to be a "
                "surprisingly effective negotiator."
            ),
            "failure": (
                "Bramble eats your sash, your speech and the mayoral "
                "chain, then stages a coup. You are overthrown by a goat "
                "and banished to the next village."
            ),
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "stress": "-M", "happiness": "+S"}
        },
        {
            "label": "Resign immediately",
            "description": "You only wanted directions.",
            "success": (
                "You hand back the keys and the village gives you a "
                "farewell cake. They also, finally, give you directions."
            ),
            "failure": (
                "Village rules state a mayor may only resign by winning a "
                "duel against the town crier. He is 92 and undefeated. You "
                "are still mayor and now also have a bruise."
            ),
            "checks": {"stress": -1},
            "effects": {"stress": "-L", "happiness": "+S"}
        }
    ]
}
