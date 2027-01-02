# Fog You Could Spread on Toast

EVENT = {
    "id": "wx_pea_souper",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Very Thick Fog",
    "description": "The fog is so thick that you can't see the end of your own arm. Somewhere nearby, somebody is politely calling 'Hello?'",
    "options": [
        {
            "label": "Go and help",
            "description": "Follow the voice.",
            "critical_success": "You rescue a lost brass band, one trombone at a time. To say thank you, they play under your window and leave you the hat of coins.",
            "success": "You find a bewildered postman and lead him to safety and a biscuit.",
            "mild_success": "You find them, but then you're both lost. At least you have company.",
            "mild_failure": "You spend an hour chasing your own echo.",
            "failure": "You walk into a post and spend a long time saying sorry to it.",
            "critical_failure": "You walk straight into the canal. The fog closes over, politely, and that's the last anybody sees of you.",
            "deadly": "Walked into the canal in the fog",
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
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "bus_new_driver", "option": "guide", "outcome": "win"}
                        ]
                    },
                    "success": "You once guided a whole bus home. A lost postman is nothing, and there's a biscuit in it.",
                    "failure": "You once guided a whole bus home. Today you walk into a post and spend a long time saying sorry to it.",
                },
            ],
        },
        {
            "label": "Invite the fog in",
            "description": "It looks cold.",
            "critical_success": "A well-dressed gentleman steps out of it, thanks you, and leaves a silver card for the next time you need a favour.",
            "success": "The fog curls up on the rug. Later, pale neighbours nod to you with real respect.",
            "mild_success": "It comes in halfway and won't come any further.",
            "mild_failure": "Everything smells like a graveyard.",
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
                "stress": 20,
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
        {
            "label": "Blow the fog away with your fan",
            "description": "The one that has always blown your way.",
            "critical_success": "It clears the whole town. People come out blinking and buy you things.",
            "success": "A clean, fog-free path opens in front of you all the way to the shops.",
            "mild_success": "You get a small clear patch the size of a dinner plate.",
            "mild_failure": "The flex isn't long enough.",
            "failure": "The fan blows the fog into your house.",
            "critical_failure": "It blows the hats off a funeral you couldn't see.",
            "conditions": {
                "happened": [
                    {
                        "event": "wx_last_fan",
                        "option": "ask_the_fan_who_it_prefers",
                        "outcome": "critical_success",
                    }
                ]
            },
            "effects": {"happiness": "+M", "social": "+S"},
        },
    ],
}
