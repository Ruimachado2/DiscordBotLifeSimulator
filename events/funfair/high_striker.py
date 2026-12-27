# Ring the Bell

EVENT = {
    "id": "fair_high_striker",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Ring the Bell",
    "description": (
        "The strongman game runs from WET LETTUCE at the bottom to ABSOLUTE UNIT at the bell. "
        "A small crowd has gathered and someone has handed you the mallet."
    ),
    "options": [
        {
            "label": "Swing with everything",
            "description": "Aim for the bell.",
            "critical_success": "The bell leaves the pole and is found in the next parish. The crowd carries you to the cake tent.",
            "success": "DING. You are officially an Absolute Unit, and you won't let anyone forget it.",
            "mild_success": "You reach STURDY AUNT, just below the bell. A respectable place.",
            "mild_failure": "DAMP BISCUIT. The man offers you a smaller mallet.",
            "failure": "You miss the pad entirely and dig a small trench.",
            "critical_failure": "The mallet goes over your shoulder and through the window of the ticket van, which you'll be replacing.",
            "money_lost": {"critical_failure": "-S"},
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"money": "-XS", "happiness": "+M", "fitness": "+S"},
            "sets": {"flags": ["mood_insufferable"]},
        },
        {
            "label": "Hit the sweet spot",
            "description": "There's a knack to it.",
            "critical_success": "A tiny tap, a perfect ding. The strongman himself asks to be taught.",
            "success": "You find the knack and ring the bell without breaking sweat.",
            "mild_success": "Nearly. The puck kisses the bell without a sound.",
            "mild_failure": "The knack is elsewhere today.",
            "failure": "Your gentle tap moves nothing at all, and the crowd says aww.",
            "critical_failure": "You lecture the crowd on technique, then drop the mallet on your own foot.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Hand the mallet on",
            "description": "Give it to the quietest person there.",
            "critical_success": "A tiny old lady rings the bell clean off and splits her winnings with her talent scout, you.",
            "success": "They hit the bell and look at you as though you've changed their life.",
            "mild_success": "They do moderately well and seem pleased.",
            "mild_failure": "They didn't want the mallet and now they're stuck with it.",
            "failure": "They score WET LETTUCE and blame you.",
            "critical_failure": "They drop it on the strongman's toes and point straight at you.",
            "money_gained": {"critical_success": "+S"},
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+S"},
        },
    ],
}
