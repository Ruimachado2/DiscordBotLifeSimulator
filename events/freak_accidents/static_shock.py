# A new fleece has turned the character into a walking thundercloud.

EVENT = {
    "id": "freak_static_shock",
    "title": "Highly Charged",
    "description": (
        "{name}'s new fleece is one hundred per cent polyester, and after a morning of "
        "shuffling on carpet you're now carrying enough static to light a small village. "
        "Your hair is standing straight up. Cats are fleeing. The kettle switched on when you "
        "walked past.\n\n"
        "And the door handle is metal."
    ),
    "options": [
        {
            "label": "Touch the door handle anyway",
            "description": "It'll be a little zap. You've had those before.",
            "critical_success": "A huge, beautiful spark. You feel completely refreshed and your hair is fabulous for a week.",
            "success": "ZAP. You're thrown back a step, tingly, but fine. And the door's open.",
            "mild_success": "A painful snap and a smell of singed eyebrows, but you're out.",
            "mild_failure": "The spark throws you across the hall into the coat rack.",
            "failure": "The spark can be seen from space. You wake up on the carpet.",
            "critical_failure": "Every light on the street flickers at once.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Struck by lightning from their own fleece",
        },
        {
            "label": "Take the fleece off",
            "description": "Carefully. Very carefully.",
            "critical_success": "You peel it off with a crackle like fireworks. The static rushes back into the fleece and it starts to glow. You sell it to a museum.",
            "success": "You take it off and the static goes with it. Your hair, sadly, does not come down for a day.",
            "mild_success": "It comes off with a crackle and a lot of small sparks. You're fine.",
            "mild_failure": "It gets stuck halfway over your head. The sparks are inside with you.",
            "failure": "You get stuck in it, wander into the fridge and give it a shock it'll never forget.",
            "critical_failure": "You set the fleece on fire.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-M"},
            "money_lost": {"critical_failure": "-XS"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Use your power for good",
            "description": "Charge everyone's phone. Become a hero.",
            "critical_success": "You charge every phone in the street. A grateful neighbour names their baby after you.",
            "success": "You charge a few phones and get paid in biscuits and gratitude. Your hair stays on end all week.",
            "mild_success": "You charge one phone, slightly. People are polite about it.",
            "mild_failure": "You fry someone's phone. They're less polite about it.",
            "failure": "You fry everyone's phones. The neighbours form a committee.",
            "critical_failure": "You touch the big electricity station to get more charge.",
            "text_variants": [
                {
                    "conditions": {"flags": ["war_hero"]},
                    "success": "You charge the whole of Cherry Close, as befits a hero of the war. Znarf fills in a form to thank you.",
                    "failure": "You fry everyone's phones. The street that once cheered you forms a committee.",
                },
            ],
            "checks": {"social": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": -25, "social": "-M"},
            "standing": {"failure": {"neighbours": "-2"}, "critical_success": {"neighbours": "+2"}},
            "deadly": "Tried to top up at the substation",
            "sets": {"flags": ["mood_electrified"]},
        },
        {
            "label": "Sit very still until it fades",
            "description": "Don't move. Don't touch anything. Wait.",
            "critical_success": "You sit so still you accidentally meditate. You feel wonderful, and less staticky.",
            "success": "After an hour it's all gone. You step out carefully into the world.",
            "mild_success": "It fades mostly. You give the postman a tiny zap, but nothing serious.",
            "mild_failure": "It fades slowly. You miss the whole day.",
            "failure": "The one cat that didn't flee sits on you, and you both get a nasty shock.",
            "critical_failure": "It doesn't fade. It builds.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wx_last_fan",
                                "option": "ask_the_fan_who_it_prefers",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your fan blows the static gently off you, and you step out carefully into the world.",
                    "critical_failure": "The fan means well and blows on you. It doesn't fade. It builds.",
                },
            ],
        },
    ],
}
