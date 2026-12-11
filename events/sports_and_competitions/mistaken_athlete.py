# Mistaken for a Pro

EVENT = {
    "id": "sport_mistaken_athlete",
    "title": "Mistaken for a Pro",
    "description": (
        "You wander into the stadium looking for the toilets and a coach "
        "grabs you by the shoulders. 'Big Steve! You made it!' Before you "
        "can explain, you're in a kit with 'BIG STEVE' on the back.\n\n"
        "The cup final is about to kick off. 60,000 fans are chanting "
        "your (not your) name."
    ),
    "options": [
        {
            "label": "Play like your life depends on it",
            "description": "You've watched football. Basically the same thing.",
            "success": "You score with your face in the 89th minute. The real Big Steve, watching from the toilets, weeps with pride. You are offered a contract.",
            "failure": "You score a magnificent goal. In your own net. Twice. The fans write a song about you. It is not a nice song.",
            "checks": {"health": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "stress": "+S"},
            "failure_effects": {"health": "-L", "happiness": "-S"}
        },
        {
            "label": "Become the goalkeeper",
            "description": "Just stand there and be big.",
            "success": "You stand completely still and every shot somehow hits you. The papers call it 'the greatest goalkeeping display ever'. You were just frozen in fear.",
            "failure": "You spend the match sitting in the goal eating a sandwich someone threw at you. The final score is 14-0.",
            "checks": {"stress": -1, "health": 1},
            "effects": {"social": "+L", "happiness": "+M"}
        },
        {
            "label": "Fake an injury immediately",
            "description": "Roll around until they sub you off.",
            "success": "Your performance is so dramatic that a theatre director in the crowd casts you in their next play. You never have to touch a ball again.",
            "failure": "The physio sprays you with the magic spray and you are declared 'fully fit'. You are put straight back on. Now everyone is watching you.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "social": "+S"}
        },
        {
            "label": "Sign the contract quickly",
            "description": "Before anyone realises.",
            "success": "You sign a three-year deal and immediately retire 'due to a sore toe'. The money is excellent. Nobody ever finds out.",
            "failure": "The real Big Steve turns up just as you're signing. He is enormous. He is not happy. He takes the pen.",
            "checks": {"money": 1, "intelligence": 1},
            "effects": {"money": "+M", "stress": "-S"}
        }
    ]
}
