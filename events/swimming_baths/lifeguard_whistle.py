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
            "mild_success": "It was someone behind you, but she will remember that you said sorry.",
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
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "swim_big_slide",
                                "option": "walk_back_down_the_stairs",
                                "outcome": "failure",
                            }
                        ]
                    },
                    "success": "It's the same lifeguard who sent you back down the Kraken. You say sorry for both, she nods, and you're friends now.",
                    "failure": "It's the lifeguard from the flume stairs, and you apologise for that as well, at such length that she blows again to stop it.",
                },
            ],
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
            "conduct": "shifty",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "swim_brenda_returns",
                                "option": "hand_it_back_with_a_bow",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Brenda, noodle restored, waves you into the middle of her class and dares the lifeguard to say anything.",
                    "mild_success": "Brenda hides you in her class, at the price of doing every last bit of it.",
                },
            ],
            "description": "Put your goggles on and drift away.",
            "critical_success": "Flawless. She spends the afternoon looking for the other you.",
            "success": "You slip into the aqua aerobics class and blend in beautifully.",
            "mild_success": "You get away with it, but must now do the whole aqua aerobics class.",
            "mild_failure": "Your goggles are on upside down and she isn't fooled.",
            "failure": "She follows you round the side, whistling in time with your strokes.",
            "critical_failure": "She describes you to everyone over the loudspeakers, and not kindly.",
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
        {
            "label": "Offer to count lengths for her",
            "description": "Make peace by counting.",
            "critical_success": "She has heard of your counting. She lowers the whistle, climbs down and gives you the chair for ten whole minutes.",
            "success": "'The sponsored swim counter!' Whatever you did is forgotten and you count together until closing.",
            "mild_success": "She accepts, though it was about running, and mentions it anyway.",
            "mild_failure": "You lose count at seven and she remembers what she blew for.",
            "failure": "The man from the sponsored swim is still insisting he did two more, and she takes his side.",
            "critical_failure": "You count so loudly that the aqua aerobics class loses its place and turns on you.",
            "conditions": {
                "happened": [
                    {
                        "event": "swim_galas_length",
                        "option": "count_everyone_else_s_lengths",
                        "outcome": "win",
                    }
                ]
            },
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
