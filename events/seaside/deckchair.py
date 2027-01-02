# Person Versus Deckchair

EVENT = {
    "id": "sea_deckchair",
    "stages": ["adult", "senior"],
    "title": "Person Versus Deckchair",
    "description": (
        "The deckchair lies on the shingle in a heap of wood and stripes. "
        "A row of holidaymakers has turned their chairs, all perfectly assembled, to watch."
    ),
    "options": [
        {
            "label": "Trust your instincts",
            "description": "How hard can it be?",
            "critical_success": "One flick of the wrist and it stands. The audience gasps.",
            "success": "Up on the third try. You sit like royalty.",
            "mild_success": "It stands, at an angle. You sit at an angle.",
            "mild_failure": "It folds the moment you trust it.",
            "failure": "Your fingers are trapped and the beach enjoys every second.",
            "critical_failure": "You end up wearing it, and have to be cut out with help.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -15, "happiness": "-S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Study the joints first",
            "description": "It is a simple machine.",
            "critical_success": "You assemble it flawlessly and then run a short, popular clinic for others.",
            "success": "Your study pays off. A good, solid chair.",
            "mild_success": "It takes until the sun goes in, but it stands.",
            "mild_failure": "You understand it completely and still cannot do it.",
            "failure": "You have built something, but not a chair.",
            "critical_failure": "It snaps and the man in charge wants you to pay for it.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "money_lost": {"critical_failure": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "travel_campsite_gale",
                                "option": "hold_the_tent_down",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "After wrestling a tent in a gale, a deckchair is a simple matter.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sea_shingle_dispute",
                                "option": "take_round_a_peace_pie",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "Since the peace pie, the neighbours at Hut 12 have been friendly. They hold one end while you work. A good, solid chair.",
                    "failure": "The Hut 12 neighbours shout advice from over the old line of pebbles. You have built something, but not a chair.",
                },
            ],
        },
        {
            "label": "Sit on a towel",
            "description": "Admit nothing.",
            "critical_success": "Lying flat, you have the most restful afternoon of your year while others wrestle their chairs.",
            "success": "Comfortable enough. Nobody can collapse a towel.",
            "mild_success": "Lumpy, but peaceful.",
            "mild_failure": "Every stone is under you personally.",
            "failure": "The attendant charges you for the chair you are not using.",
            "critical_failure": "You doze off and wake up bright pink on one side only.",
            "difficulty": "easy",
            "effects": {"stress": "-S", "health": "+S"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Fetch the chairs from Hut Thirteen",
            "description": "Already assembled. Very smug.",
            "conditions": {
                "happened": [{"event": "sea_beach_hut", "outcome": "win"}],
                "not_happened": [
                    {"event": "sea_beach_hut", "option": "rent_it_to_strangers", "outcome": "loss"}
                ],
            },
            "critical_success": "You stroll back with two striped chairs and a full kettle. The beach rises to its feet.",
            "success": "Up, striped and solid. You watch other people struggle.",
            "mild_success": "One chair and a slight wobble.",
            "mild_failure": "You left the key at home.",
            "failure": "Somebody has to mind the hut, and it is a long walk.",
            "critical_failure": "The chairs from the hut fold too, both of them, on you.",
            "difficulty": "easy",
            "effects": {"happiness": "+M", "stress": "-S"},
        },
    ],
}
