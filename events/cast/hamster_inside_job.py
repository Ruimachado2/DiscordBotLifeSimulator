# Gerald, the escaped hamster, comes back with a very small favour.

EVENT = {
    "id": "cast_hamster_inside_job",
    "title": "Gerald Calls In a Favour",
    "description": (
        "There's a tiny knock at the window. It's {hamster}, in his rucksack, with a map "
        "of the neighbourhood and a look of great purpose.\n\n"
        "'I owe you one,' he squeaks, in the way hamsters squeak when they mean it. "
        "'I know a few people. Small people. They get everywhere.'"
    ),
    "conditions": {"cast": {"hamster": {"min": 1}}},
    "weight": 3,
    "options": [
        {
            "label": "Let him scout the neighbourhood",
            "description": "No door in town is closed to a hamster.",
            "critical_success": "{hamster} comes back with a tiny envelope: a lost wallet, a forgotten tenner and the address of someone who owes you £40. He is very pleased with himself.",
            "success": "{hamster} reports back with directions to a pound coin under a sofa and a rumour about a car boot sale. You're up on the day.",
            "mild_success": "{hamster} finds some loose change in the next street. He wants a sunflower seed for his trouble.",
            "mild_failure": "{hamster} gets lost in a drain and is gone all afternoon. He comes back smelling of drain.",
            "failure": "{hamster} is chased off by a terrier and returns with nothing, trembling and sulking.",
            "critical_failure": "{hamster} 'borrows' a stranger's sandwich on your behalf. You are now known on the street as the person with the hamster.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_hamster_study_buddy",
                                "option": "let_him_quiz_you",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "{hamster} reports back as thoroughly as he once quizzed you, with flashcards: a pound coin under a sofa and a rumour about a car boot sale.",
                    "failure": "{hamster} is chased off by a terrier and loses every one of his flashcards.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"hamster": "+1"}},
            "failure_sets": {"cast": {"hamster": "-1"}},
        },
        {
            "label": "Ask him to watch your back",
            "description": "A very small bodyguard. Very serious about it.",
            "critical_success": "{hamster} spends the day on your shoulder, glaring at everyone. Nobody is rude to you once. Somebody apologises in advance.",
            "success": "{hamster} rides in your hood and squeaks at anyone who gives you trouble. It's a surprisingly quiet day.",
            "mild_success": "{hamster} mostly sleeps in your pocket, but he sleeps protectively.",
            "mild_failure": "{hamster} falls out of your pocket on the bus. A kind stranger returns him, and he is mortified.",
            "failure": "{hamster} bites a bus inspector by mistake. You are asked to leave the bus.",
            "critical_failure": "{hamster} challenges a pigeon to a fight outside the shops. There is a crowd, and a video.",
            "text_variants": [
                {
                    "conditions": {"flags": ["wanted_geese"]},
                    "success": "{hamster} rides in your hood and squeaks at every goose on the high street. Not one of them tries anything. It's a quiet day.",
                    "failure": "{hamster} takes on a goose single-pawed. He survives. So, unfortunately, does the goose's opinion of you.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "sets": {"cast": {"hamster": "+1"}},
            "failure_sets": {"cast": {"hamster": "-1"}},
        },
        {
            "label": "Give him a sunflower seed and a thank-you",
            "conduct": "kind",
            "description": "Favours aren't always a business.",
            "critical_success": "{hamster} is so moved that he does a little dance on the table. It's the nicest thing that has happened all week.",
            "success": "{hamster} accepts the seed with great dignity and keeps it in his cheek for later. You feel oddly warm.",
            "mild_success": "{hamster} nods, takes the seed, and goes back to his compost heap. A kind of friendship.",
            "mild_failure": "The seed is the wrong sort. {hamster} says nothing, but he does leave it on your pillow.",
            "failure": "{hamster} thinks you didn't want his help. He leaves without a word, rucksack held a little too high.",
            "critical_failure": "You give him a raisin by mistake. {hamster} stares at it, then at you, then walks out in perfect silence.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"cast": {"hamster": "+1"}},
            "failure_sets": {"cast": {"hamster": "-2"}},
        },
        {
            "label": "Tell him you're fine",
            "description": "You can't take a favour from a hamster.",
            "critical_success": "{hamster} salutes. He respects people who don't need him. He leaves you a tiny gold star anyway.",
            "success": "{hamster} nods and scurries off. A quiet, ordinary day.",
            "mild_success": "{hamster} shrugs, which is hard in a rucksack, and goes.",
            "mild_failure": "{hamster} looks relieved and a bit sad. He leaves his map on the windowsill, just in case.",
            "failure": "{hamster} takes it personally. Your slippers go missing for a week.",
            "critical_failure": "{hamster} stalks off and returns an hour later with a very small, very formal letter of complaint.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "failure_sets": {"cast": {"hamster": "-1"}},
        },
    ],
}
