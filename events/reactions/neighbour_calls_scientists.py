# The nosy neighbour reports the mutation to the authorities.

EVENT = {
    "id": "reaction_neighbour_calls_scientists",
    "reaction": "mutation",
    "followup_only": True,
    "conditions": {"cast": {"neighbour": "met"}},
    "title": "Men in White Coats",
    "description": (
        "There's a van outside with 'DEPARTMENT OF UNUSUAL BIOLOGY' on the side. "
        "Two people in white coats are on your doorstep, holding clipboards.\n\n"
        "Behind the net curtains next door, {neighbour} gives you a little wave."
    ),
    "options": [
        {
            "label": "Invite them in for tea",
            "description": "Be helpful. Be ordinary. Be a bit mutated.",
            "critical_success": "The scientists are delighted. They pay you a consultancy fee, give you a certificate and tell {neighbour} on the way out that you're 'a national treasure'.",
            "success": "They measure you, thank you, and leave a voucher for the garden centre. Harmless, in the end.",
            "mild_success": "They take some notes and a lot of biscuits. You'll probably never hear from them again.",
            "mild_failure": "They're very interested. A bit too interested. They promise to 'be in touch'.",
            "failure": "They take samples. Lots of samples. You've been poked all over, and you look like it.",
            "critical_failure": "They tag you like a wild animal. The tag beeps every hour. {neighbour} complains about the beeping.",
            "checks": {"social": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+M"},
            "critical_failure_effects": {"stress": 35},
        },
        {
            "label": "Pretend nobody's home",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "cast_neighbour_telescope", "option": "keep_a_faithful_log"}
                        ]
                    },
                    "success": "You know exactly what {neighbour} can see from that window, having looked. You lie flat in the one blind spot until the van goes.",
                    "failure": "You forget that you know the blind spot is behind the shed, not the sofa. They see you through the window.",
                }
            ],
            "description": "Lie on the floor until they go away.",
            "critical_success": "They give up after ten minutes and knock on {neighbour}'s door instead. They spend an hour questioning {neighbour}. Beautiful.",
            "success": "They leave a card through the letterbox and go. You bin it.",
            "mild_success": "They go, eventually. You've been lying on the hall carpet for two hours.",
            "mild_failure": "They wait in the van all day. You can't leave the house, so you eat cereal for every meal.",
            "failure": "Your mutation gives you away (a twitch, a glow, a noise). They see it through the window and write something down.",
            "critical_failure": "They come back with a warrant, a net and {neighbour}, who's brought a flask.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Tell them {neighbour} is the real mutant",
            "text_variants": [
                {
                    "conditions": {"cast": {"neighbour": {"max": -1}}},
                    "success": "You've been waiting for this. You describe {neighbour}'s feet with such feeling that the van goes next door at a run.",
                    "failure": "{neighbour} has been expecting you to try something, and has a folder of photos of you, dated.",
                }
            ],
            "description": "Have you ever seen their feet?",
            "critical_success": "The scientists find something truly odd about {neighbour}'s feet. {neighbour} is taken away for 'tests' for a week. The street has never been so quiet.",
            "success": "The scientists go next door instead. {neighbour} spends an afternoon explaining their feet. They won't be calling anyone again soon.",
            "mild_success": "They write both your names down. At least {neighbour} is in trouble too.",
            "mild_failure": "The scientists don't believe you. {neighbour} heard everything through the wall.",
            "failure": "{neighbour} brings out a folder of photos of you, dated. The scientists are very impressed with it.",
            "critical_failure": "{neighbour} has perfectly normal feet and a lawyer. You now have a letter about telling lies about people.",
            "checks": {"intelligence": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": 20, "social": "-S"},
            "failure_sets": {"cast": {"neighbour": "-2"}},
        },
        {
            "label": "Show them your death certificate",
            "description": "They can't study somebody who isn't there.",
            "critical_success": "They read it, apologise to your family for their loss and leave a small wreath. You keep the wreath.",
            "success": "Their form has no box for this. They go back to the van to think, and then drive off.",
            "mild_success": "They agree to study you after your death, at some later date.",
            "mild_failure": "They note that the certificate has been cancelled, but admire the stamp.",
            "failure": "A talking dead person is far more interesting than a mutant. They call for a bigger van.",
            "critical_failure": "They take your certificate away to study as well.",
            "conditions": {"experiences": ["declared_dead"]},
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
