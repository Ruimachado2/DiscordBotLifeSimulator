# A frog in Flumpania.

EVENT = {
    "id": "flumpania_frog_royalty",
    "title": "Your Highness",
    "description": "A frog in Flumpania is a serious matter. A crowd has gathered, a band is tuning up and an elderly man in a sash is holding a very small crown.",
    "place": "flumpania",
    "forms": ["frog"],
    "weight": 3,
    "conditions": {},
    "options": [
        {
            "label": "Accept the crown",
            "description": "Just for today.",
            "critical_failure": "They realise you're an ordinary frog. You're chased round a fountain.",
            "failure": "The crown is heavy and you sink.",
            "mild_failure": "You reign over one bucket.",
            "mild_success": "A pleasant day of waving.",
            "success": "You're carried about on a cushion and fed well.",
            "critical_success": "A national holiday is declared in your honour, with soup.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "allot_frog_pond",
                                "option": "join_the_frogs",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Word of Plot Nine has travelled. You are carried about on a cushion as a friend of the pond.",
                }
            ],
        },
        {
            "label": "Let a duchess kiss you",
            "description": "She's been practising.",
            "critical_failure": "She has a cold. Now so do you.",
            "failure": "Nothing happens, except embarrassment.",
            "mild_failure": "You turn briefly pink.",
            "mild_success": "A tingle, and you're yourself again, on a cushion.",
            "success": "You stand up, fully human, to great applause.",
            "critical_success": "You're human again, and so delighted is the duchess that she throws you a party.",
            "difficulty": "hard",
            "checks": {
                "happiness": 1,
            },
            "sets": {
                "form": "human",
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
                "happiness": "-S",
            },
        },
        {
            "label": "Hop to the airport",
            "description": "Home has fewer bands.",
            "critical_failure": "You're returned to the sash man by a helpful porter.",
            "failure": "You board the wrong trolley and go round all day.",
            "mild_failure": "You miss the flight by a hop.",
            "mild_success": "You ride home in a kind stranger's hat.",
            "success": "You slip aboard and get a window seat.",
            "critical_success": "The pilot salutes you and lets you fly the last bit.",
            "checks": {
                "intelligence": 1,
            },
            "sets": {
                "place": "home",
            },
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
