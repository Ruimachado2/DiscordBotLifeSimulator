# The Egg Has Opinions

EVENT = {
    "id": "sport_sentient_egg_race",
    "stages": ["teen"],
    "title": "The Egg Has Opinions",
    "description": (
        "It's school sports day and you've been entered in the egg-and-spoon "
        "race. The PE teacher hands you your egg. The egg clears its throat.\n\n"
        "'Right,' says the egg. 'I've done this before. Do exactly as I say, and nobody gets scrambled.'"
    ),
    "options": [
        {
            "label": "Do as the egg says",
            "description": "It sounds like it knows what it's doing.",
            "critical_success": "The egg coaches you to a record-breaking time, then hatches into a tiny bird that salutes you and flies off. You win a certificate and a life lesson.",
            "success": "'Left. Left. Lean. NOW.' You win easily. The egg takes all the credit in the school newsletter.",
            "mild_success": "You come second. The egg is very angry and gives you a long speech about commitment on the bus home.",
            "mild_failure": "The egg's instructions get more and more personal. 'And stand up straight.' You finish fourth, slightly hurt.",
            "failure": "The egg leads you confidently in the wrong direction, into the car park. 'Shortcut,' it says. It is not.",
            "critical_failure": "The egg panics at the finish line, jumps and smashes on the PE teacher's whistle. The whole school saw. The egg's last words were 'Tell my mum'.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "critical_failure_effects": {"happiness": -30},
        },
        {
            "label": "Ignore the egg and sprint",
            "description": "You don't take orders from breakfast.",
            "critical_success": "You run so fast that the wind holds the egg on the spoon. You win, and the egg, impressed, goes quiet for the first time.",
            "success": "You run, the egg screams the whole way, and you win. Nobody else heard the screaming. Probably for the best.",
            "mild_success": "You win your heat but the egg sulks so hard in the final that it rolls off on purpose. Silver.",
            "mild_failure": "The egg wobbles on purpose just to annoy you. You finish last but intact. Morally, a draw.",
            "failure": "You trip over your own shoelace and the egg lands on your head. It's furious. It's also all over your hair.",
            "critical_failure": "You fall face-first into the long-jump sand pit, egg and all. You're found by the caretaker at lunchtime.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": -15},
            "failure_sets": {"flags": ["mood_humiliated"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "school_egg_and_spoon_final", "option": "eat_the_egg"}
                        ]
                    },
                    "success": "'I know what you did at the last final,' the egg screams, the whole way. You win anyway.",
                    "mild_success": "The egg has heard about the one you ate. It spends the race giving a tearful speech, and you still finish.",
                    "failure": "The egg says this is for its cousin, the one you ate, and throws itself at your head.",
                }
            ],
        },
        {
            "label": "Help the egg escape",
            "conduct": "kind",
            "description": "It clearly has bigger dreams than this.",
            "critical_success": "You smuggle the egg out in your PE bag. Weeks later a postcard arrives from the coast: 'Living the dream. Hatched. Eternally grateful.'",
            "success": "You sneak the egg into the hedge and run with a potato instead. Nobody notices. The egg winks.",
            "mild_success": "The egg gets away, but you're caught with a potato on a spoon and given a detention for 'egg fraud'.",
            "mild_failure": "You let the egg go and it rolls straight into the staff room. The teachers have questions.",
            "failure": "The PE teacher catches you running off with school equipment. Detention, and the egg is put in the fridge.",
            "critical_failure": "The egg was a decoy. It was working for the PE teacher all along. You're grounded for a month for reasons nobody can explain.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
