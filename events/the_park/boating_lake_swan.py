# The Pedalo Incident

EVENT = {
    "id": "park_boating_lake_swan",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Pedalo Incident",
    "description": "The last pedalo on the boating lake is shaped like a swan, and a real swan has taken it personally.",
    "options": [
        {
            "label": "Pedal like mad",
            "description": "Outrun nature.",
            "critical_success": "You leave waves like a speedboat. The swan gives up, and the hire man pays you back for the great show.",
            "success": "You reach the far side with all your limbs.",
            "mild_success": "You escape, but only in circles.",
            "mild_failure": "A pedal comes off. You're charged for it.",
            "failure": "The swan boards. You surrender the captaincy and your sandwich.",
            "critical_failure": "Both swans, plastic and real, team up. The pedalo goes down and you go with it, still pedalling. The plastic one has been smiling throughout.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+M", "money": "-XS"},
            "money_gained": {"critical_success": "+XS"},
            "money_lost": {"mild_failure": "-XS"},
            "failure_sets": {"flags": ["mood_soggy"]},
            "deadly": "Sunk by two swans, one of them plastic",
        },
        {
            "label": "Negotiate",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pet_swan_toll",
                                "option": "go_back_and_get_a_crust",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "This swan has heard you pay quickly on the footbridge. It waves you through.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pet_swan_toll",
                                "option": "jump_the_barrier",
                                "outcome": "win",
                            }
                        ]
                    },
                    "mild_failure": "The swan has heard about someone who doesn't pay the toll, and asks to see your receipt.",
                    "failure": "Word from the footbridge: you don't pay. The swan sees no reason to talk.",
                },
            ],
            "description": "Speak calmly. Make no sudden moves.",
            "critical_success": "The swan is so charmed that it escorts you round the lake like royalty.",
            "success": "You reach an understanding. The swan goes its way.",
            "mild_success": "The swan allows you the shallow end.",
            "mild_failure": "The swan hisses at your opening statement.",
            "failure": "You say the wrong thing about its eggs.",
            "critical_failure": "The swan pecks a hole in the pedalo and watches you go down with it.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Watch from the shore",
            "description": "Buy an ice lolly and enjoy it.",
            "critical_success": "The show is superb and the hire man, needing a witness, treats you to a double cone.",
            "success": "You enjoy your lolly while someone else fights the swan.",
            "mild_success": "The lolly melts faster than you can eat it.",
            "mild_failure": "The swan comes ashore for your lolly.",
            "failure": "You're splashed head to toe by the action.",
            "critical_failure": "You're asked to be a witness and the paperwork takes the whole day.",
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Offer the peace loaf again",
            "description": "It worked on a goose.",
            "critical_success": "The swan accepts the loaf, climbs into the back seat and lets you pedal it round like a king.",
            "success": "The swan takes the loaf to the far bank and leaves you be.",
            "mild_success": "The swan takes half and watches the rest closely.",
            "mild_failure": "A goose arrives to ask why the swan got your loaf.",
            "failure": "The swan has heard about you and geese, and hisses.",
            "critical_failure": "Swan and goose both turn up, and the pedalo goes down with all loaves.",
            "conditions": {
                "happened": [
                    {
                        "event": "pet_goose_vendetta",
                        "option": "offer_a_peace_loaf",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "standing": {"mild_failure": {"geese": "-1"}},
        },
        {
            "label": "Send for a frog escort",
            "key": "member_frog_escort",
            "description": "Ambassadors don't pedal alone.",
            "conditions": {"flags": ["member_frogs"]},
            "critical_success": "Four hundred frogs tow you round the lake at a stately pace. The swan salutes, or something close to it.",
            "success": "A line of frogs surrounds the pedalo to protect you, and the swan changes its mind.",
            "mild_success": "A handful turn up and croak sternly. It's enough, if you stick to the edge.",
            "mild_failure": "They turn up and demand a reception first.",
            "failure": "The swan never signed the frog agreement. Your frogs dive, and you're on your own.",
            "critical_failure": "Your escort climbs aboard for safety and the pedalo sinks under the weight of them.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "failure_sets": {"flags": ["mood_soggy"]},
        },
    ],
}
