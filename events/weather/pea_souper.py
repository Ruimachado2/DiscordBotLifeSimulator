# Fog You Could Spread on Toast

EVENT = {
    "id": "wx_pea_souper",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Fog You Could Spread on Toast",
    "description": "A fog has come down so thick that the other end of your own arm is a rumour. Somewhere nearby, somebody is politely calling 'Hello?'",
    "options": [
        {
            "label": "Go and help",
            "description": "Follow the voice.",
            "critical_success": "You rescue a lost brass band, one trombone at a time. They play under your window in gratitude, and leave the hat behind.",
            "success": "You find a bewildered postman and lead him to safety and a biscuit.",
            "mild_success": "You find them, but then you're both lost, companionably.",
            "mild_failure": "You spend an hour chasing your own echo.",
            "failure": "You walk into a bollard and apologise to it at length.",
            "critical_failure": "You fall in the canal, and so does your wallet, which stays there.",
            "checks": {
                "health": 1,
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
        },
        {
            "label": "Invite the fog in",
            "description": "It looks cold.",
            "critical_success": "A well-dressed gentleman steps out of it, thanks you, and leaves a silver card for the next time you need a favour.",
            "success": "The fog curls up on the rug. Later, pale neighbours nod to you with real respect.",
            "mild_success": "It comes in halfway and will not commit.",
            "mild_failure": "Everything smells of churchyard.",
            "failure": "It fills every room and you can't find the kettle for a day.",
            "critical_failure": "Someone came in with it. They're very polite and they've had the good towels.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "rep": {
                    "vampires": "+1",
                },
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Stay in with a blanket",
            "description": "It'll lift.",
            "critical_success": "You finish a jigsaw of a lighthouse, and somehow the real fog lifts as you place the last piece.",
            "success": "A snug, quiet day with soup.",
            "mild_success": "Snug, but the last jigsaw piece is missing.",
            "mild_failure": "You get restless and pace.",
            "failure": "You convince yourself the fog is looking in.",
            "critical_failure": "It is looking in.",
            "difficulty": "easy",
            "effects": {
                "stress": "-M",
                "health": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "critical_failure_sets": {
                "flags": ["mood_paranoid"],
            },
        },
    ],
}
