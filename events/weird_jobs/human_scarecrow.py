# The Human Scarecrow

EVENT = {
    "id": "job_human_scarecrow",
    "stages": ["young_adult", "adult"],
    "title": "The Human Scarecrow",
    "description": (
        "The farmer's scarecrow has retired to the coast, so you've been hired to stand in "
        "the cornfield in a straw hat with your arms out from dawn till dusk. The pay is "
        "decent and the view is lovely.\n\n"
        "On day one, a crow lands on your arm with a little briefcase. It would like to "
        "negotiate."
    ),
    "options": [
        {
            "label": "Negotiate with the crows",
            "description": "Half the corn, and they leave the rest alone.",
            "critical_success": "You broker a peace treaty that lasts a generation. The crows guard the field for free. The farmer names her tractor after you.",
            "success": "The crows agree to a fair deal. They take the corn by the hedge and leave the rest. The farmer is delighted.",
            "mild_success": "The crows accept your terms, then add a rule about weekend crisps. It's sort of a deal.",
            "mild_failure": "The crows bring a lawyer. It's a magpie. You lose every point.",
            "failure": "The crows take all the corn and your hat, and leave you a receipt.",
            "critical_failure": "The crows form a union with the field mice. The farmer finds you tied to your own post with farm string.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Stand perfectly still",
            "description": "Be the scarecrow. Feel the straw.",
            "critical_success": "You stand so still a family of wrens nests in your hat. It's peaceful and you've never felt so at one with nature.",
            "success": "The crows stay away all day. You come home with a sunburnt nose and a deep sense of calm.",
            "mild_success": "The crows mostly stay away, but one keeps landing on your head to check you're real.",
            "mild_failure": "Your nose itches at noon and you sneeze. Every crow for a mile sees you. They laugh, in crow.",
            "failure": "You stand so still a tourist coach stops to take photos. You're in a hundred holiday albums, looking pained.",
            "critical_failure": "You stand so still the farmer forgets you're a person and leaves you out over the bank holiday.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"money": "+S", "stress": "-M"},
        },
        {
            "label": "Do a terrifying dance",
            "description": "Flail. Wail. Commit.",
            "critical_success": "Your dance is so frightening the crows leave the county. A dance company wants to sign you.",
            "success": "The crows scatter in horror. The farmer's crop is saved and she joins in with the dance.",
            "mild_success": "The crows leave, but your knees are ruined. You limp home, a hero.",
            "mild_failure": "The crows think you're doing a mating dance. They start dancing back. It's awkward for everyone.",
            "failure": "You flail into an electric fence. The crows enjoy the light show.",
            "critical_failure": "Your dance goes viral as 'farmer's field possessed'. A vicar turns up to perform an exorcism on you.",
            "checks": {"fitness": 1, "happiness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Wrestle the crow boss",
            "description": "One big crow. One bigger human. Probably.",
            "critical_success": "You pin the crow boss with a perfect move. The crows bow, give you a tiny crown and leave forever.",
            "success": "After a fierce scuffle in the corn, the crow boss retreats. The flock respects you now.",
            "mild_success": "You win, sort of. The crow boss leaves, but takes your hat as a trophy.",
            "mild_failure": "The crow boss calls in his cousins. You run for the farmhouse with crows in your hair.",
            "failure": "The crow boss is enormous and has done this before. You're pecked raw and left in the ditch.",
            "critical_failure": "The whole flock lifts you into the sky. The farmer watches you go over the hill.",
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"money": "+L", "happiness": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Carried off by a very well organised flock of crows",
        },
        {
            "label": "Juggle turnips at them",
            "description": "Scarecrows don't usually juggle. That's why it might work.",
            "critical_success": "The crows have never seen anything like it. They sign a lifelong treaty in return for a weekly show.",
            "success": "The crows settle down to watch and forget all about the corn.",
            "mild_success": "They watch politely and eat during the interval.",
            "mild_failure": "You drop a turnip on the crow with the briefcase.",
            "failure": "They join in, with the farmer's eggs.",
            "critical_failure": "A turnip goes through the farmhouse window while you're shouting 'ta-da'.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "money": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "conditions": {
                "experiences": [
                    "juggling",
                ],
            },
        },
    ],
}
