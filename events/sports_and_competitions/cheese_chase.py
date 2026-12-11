# The Great Cheese Chase

EVENT = {
    "id": "sport_cheese_chase",
    "title": "The Great Cheese Chase",
    "description": (
        "Every year the village of Lower Wobbling rolls a 20-kilo wheel "
        "of cheese down the steepest hill in the county, and everyone "
        "throws themselves after it. This year you have somehow signed up.\n\n"
        "The hill is wet. The cheese is enormous. The ambulance is "
        "already parked at the bottom, engine running."
    ),
    "options": [
        {
            "label": "Sprint after the cheese",
            "description": "Pure speed. No plan. Glory awaits.",
            "success": "You fly down the hill like a majestic gazelle, catch the cheese and are carried through the village on a sea of shoulders. You eat cheese for a year.",
            "failure": "You tumble the entire way down, overtake the cheese, and are then run over by the cheese. The local paper's headline is just 'CHEESED'.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "stress": "+XS"},
            "failure_effects": {"health": "-XXL", "happiness": "-S"},
            "deadly": "Flattened by a runaway wheel of cheese"
        },
        {
            "label": "Roll down like a log",
            "description": "Become the cheese. Think like the cheese.",
            "success": "Your aerodynamic roll is flawless. You reach the bottom before the cheese has even started. The judges are baffled but award you a medal.",
            "failure": "You roll off course, through a hedge, through a garden party and into a duck pond. The ducks award you nothing.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"happiness": "+L", "stress": "-M"}
        },
        {
            "label": "Bring a snowboard",
            "description": "Technically not against the rules.",
            "success": "You carve down the hill in style, grab the cheese mid-air and land a perfect trick. The village changes the rules the next morning.",
            "failure": "The snowboard has no idea what to do on grass. You stop instantly while your body continues without you, cheese-first, into a tent of morris dancers.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"social": "+L", "happiness": "+M"}
        },
        {
            "label": "Run the cheese betting stall",
            "description": "Let others risk their necks. You hold the money.",
            "success": "You run the most profitable cheese book in history and buy everyone in the ambulance a pint.",
            "failure": "A rogue cheese crashes through your stall at 70mph. Your money is scattered across three fields and partly eaten by a cow.",
            "checks": {"money": 1, "intelligence": 1},
            "difficulty": "easy",
            "effects": {"money": "+S", "stress": "-S"}
        }
    ]
}
