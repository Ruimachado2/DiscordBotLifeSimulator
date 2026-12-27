# Three Blasts of the Whistle

EVENT = {
    "id": "swim_lifeguard_whistle",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Three Blasts of the Whistle",
    "description": "The lifeguard, up in her tall chair, blows her whistle three times and points directly at you. You have no idea what you've done.",
    "options": [
        {
            "label": "Apologise at once",
            "description": "For whatever it is.",
            "critical_success": "She's so moved that she lets you have a go on the whistle.",
            "success": "It was about running. You say sorry, she nods, and you're friends now.",
            "mild_success": "It was someone behind you, but the apology is noted and banked.",
            "mild_failure": "You apologise for the wrong thing and now she knows about that too.",
            "failure": "Your apology goes on so long that she blows again to stop it.",
            "critical_failure": "You confess to something from years ago. The whole pool hears.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+S",
                "stress": "-XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "critical_failure_sets": {
                "flags": ["mood_humiliated"],
            },
        },
        {
            "label": "Ask what rule it was",
            "description": "You've read the board. All of it.",
            "critical_success": "There is no such rule. She climbs down, shakes your hand and crosses it off the board.",
            "success": "She can't find it on the board either and lets you off with respect.",
            "mild_success": "It's rule nineteen, No Lurking. You agree to lurk less.",
            "mild_failure": "She reads you all thirty rules while you get cold.",
            "failure": "You're sent to sit on the side for ten minutes to think about lurking.",
            "critical_failure": "Banned from the deep end until further notice. The notice has no date on it.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Pretend to be someone else",
            "description": "Put your goggles on and drift away.",
            "critical_success": "Flawless. She spends the afternoon looking for the other you.",
            "success": "You slip into the aqua aerobics class and blend in beautifully.",
            "mild_success": "You get away with it, but must now do the whole aqua aerobics class.",
            "mild_failure": "Your goggles are on upside down and she isn't fooled.",
            "failure": "She follows you round the side, whistling in time with your strokes.",
            "critical_failure": "She announces your full description over the tannoy, unflatteringly.",
            "conditions": {
                "personality": {
                    "daring": {
                        "min": 1,
                    },
                },
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
