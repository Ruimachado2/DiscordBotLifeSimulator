# The Interpretive Dance Assembly

EVENT = {
    "id": "school_interpretive_assembly",
    "stages": ["teen"],
    "title": "The Interpretive Dance Assembly",
    "description": (
        "The head teacher has returned from a weekend course with a new idea. "
        "Every assembly will now feature one pupil performing an interpretive "
        "dance about the school's values.\n\n"
        "This week the value is 'punctuality'. This week the pupil is you."
    ),
    "options": [
        {
            "label": "Give it everything",
            "description": "Become punctuality.",
            "critical_success": "Your dance is so moving that the whole school arrives early for a month. The head teacher has it painted as a mural.",
            "success": "It's strange, but it's brilliant. You get a standing ovation from Year 7.",
            "mild_success": "It's mostly arm-waving, but the dinner ladies clap and you live to tell the tale.",
            "mild_failure": "You trip over the overhead projector lead in the middle of 'tick-tock'.",
            "failure": "The silence after you finish is the loudest thing you've ever heard.",
            "critical_failure": "Your trousers fall down at the big finish. It is the most punctual thing anyone has ever seen.",
            "checks": {"social": 1, "fitness": 1},
            "effects": {"social": "+L", "happiness": "+M", "stress": "+S"},
            "failure_effects": {"social": "-M"},
            "sets": {"personality": {"outgoing": "+1"}},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "school_play",
                                "option": "audition_for_the_lead",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've played a lead before, and it shows. You get a standing ovation from Year 7, who remember the spring play.",
                    "mild_success": "It's very theatrical. Somebody shouts a line from the play and you bow by accident.",
                    "failure": "The audience expected another star turn. The silence after you finish is the loudest thing you've ever heard.",
                }
            ],
        },
        {
            "label": "Dance about lateness instead",
            "description": "Every story needs a villain.",
            "critical_success": "Your dark, brooding dance about lateness is hailed as genius. A drama school sends a letter.",
            "success": "It's a daring twist and people love it. The head teacher looks confused but proud.",
            "mild_success": "Some get it. Most think you're feeling unwell.",
            "mild_failure": "You arrive late to your own dance. It's part of the performance, you explain. Nobody believes you.",
            "failure": "The head teacher sees it as a protest and gives you detention, starting promptly at 3:30.",
            "critical_failure": "You are so convincing that the school clock stops to support you. Nobody knows what time it is for a week.",
            "checks": {"intelligence": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+L"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Pay someone to do it for you",
            "description": "There's a Year 9 who'll do anything for a fiver.",
            "critical_success": "The Year 9 is a dancing prodigy. You take the credit and the head teacher never knows.",
            "success": "The Year 9 does a passable dance in a hoodie. Nobody notices the swap.",
            "mild_success": "The Year 9 forgets halfway and does a dance called the worm. It goes down well, oddly.",
            "mild_failure": "The Year 9 takes the money and then doesn't show up. You go on in your coat.",
            "failure": "The Year 9 reveals your name at the end with a flourish.",
            "critical_failure": "The Year 9 hands out a leaflet about how much you paid. Everyone now asks you for money.",
            "checks": {"money": 1},
            "effects": {"stress": "-M", "money": "-XS"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Fake a sudden cold",
            "conduct": "shifty",
            "description": "Cough into the phone. Very convincingly.",
            "critical_success": "Your mum believes you, the head teacher believes you, and someone else does the dance. It's awful. You're delighted.",
            "success": "A day off, a box of tissues and a lot of daytime television.",
            "mild_success": "You get the day off, but they move your dance to next week.",
            "mild_failure": "Your mum takes you to the doctor, who looks at you for a long time.",
            "failure": "They make you do the dance anyway, in a scarf, sniffing.",
            "critical_failure": "You catch a real cold out of guilt and do the dance with a fever. You don't remember it. Everyone else does.",
            "checks": {"social": 1, "stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"health": -15},
        },
    ],
}
