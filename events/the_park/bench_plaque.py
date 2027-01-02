# The Plaque With Your Name

EVENT = {
    "id": "park_bench_plaque",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Plaque With Your Name",
    "description": "A bench by the rose beds has a brass plaque with your full name on it, followed by the words 'Sat Here Beautifully'. Nobody you know put it there.",
    "options": [
        {
            "label": "Sit on it beautifully",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "park_contested_bench",
                                "option": "sit_down_first",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Having won a bench before, you sit like an expert. A passer-by takes a photo.",
                },
            ],
            "description": "Live up to the plaque.",
            "critical_success": "You sit so well that strangers stop to applaud. The park keeper polishes the plaque and adds a tiny star.",
            "success": "You sit with real poise. A passer-by takes a photo.",
            "mild_success": "You sit nicely for a bit, then slump.",
            "mild_failure": "You try so hard to sit beautifully that your leg cramps.",
            "failure": "A jogger tells you, kindly, that you're not sitting well enough for it.",
            "critical_failure": "You strike a pose, slide off the back and land in the roses. The plaque seems to gleam at you.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "sets": {"flags": ["mood_smug"]},
        },
        {
            "label": "Ask the park keeper",
            "description": "Somebody must have the paperwork.",
            "critical_success": "The keeper finds the order form, signed by you, dated next year. He gives you the bench key, which benches apparently have.",
            "success": "The keeper says it's all in order and shakes your hand warmly.",
            "mild_success": "The keeper says he has the paperwork somewhere, and offers you a biscuit while he doesn't find it.",
            "mild_failure": "The keeper says he can't discuss other people's plaques, even yours.",
            "failure": "The keeper assumes you're here to complain and makes you fill in a long form.",
            "critical_failure": "The keeper checks his records, goes pale and says you're not due to have sat here yet.",
            "checks": {"social": 1},
            "effects": {"intelligence": "+S"},
            "sets": {"rep": {"council": "+1"}},
        },
        {
            "label": "Unscrew the plaque",
            "description": "It's got your name on. It's yours.",
            "critical_success": "It comes off very easily. It looks magnificent on your door.",
            "success": "You get the plaque off and nobody sees a thing.",
            "mild_success": "You get two screws out and have to leave it dangling.",
            "mild_failure": "You break your house key on the screws. The plaque doesn't budge.",
            "failure": "The park keeper catches you and confiscates your screwdriver and your dignity.",
            "critical_failure": "You're reported for defacing a memorial to yourself. There is a hearing.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "+S"},
            "money_lost": {"mild_failure": "-XS", "failure": "-XS", "critical_failure": "-S"},
            "failure_sets": {"rep": {"council": "-1"}},
        },
    ],
}
