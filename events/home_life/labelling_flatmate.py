# The Label Maker

EVENT = {
    "id": "home_labelling_flatmate",
    "stages": ["young_adult", "adult"],
    "conditions": {"living": "shared"},
    "title": "The Label Maker",
    "description": (
        "Your flatmate has bought a label maker. Everything is now "
        "labelled. The milk says 'MINE'. The kettle says 'ASK FIRST'.\n\n"
        "This morning you woke up with a label on your forehead. It says "
        "'TENANT 2'. There's a smaller one on your toe that says 'SEE "
        "RULES'."
    ),
    "options": [
        {
            "label": "Label them back",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_about_the_milk",
                                "option": "write_back_with_terms",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You once made a deal about milk through a letterbox. A label war is nothing. Your flatmate surrenders and buys you a cake labelled 'SORRY'.",
                    "failure": "You try the tone that worked through the letterbox. Your flatmate labels it 'TONE'. Then everything else.",
                },
            ],
            "description": "Get your own label maker. Go to war.",
            "critical_success": "You label everything so beautifully that your flatmate is moved to tears and declares you an artist. The flat is peaceful and very well organised.",
            "success": "Your labels are funnier than theirs. Your flatmate laughs, surrenders and buys you a cake labelled 'SORRY'.",
            "mild_success": "Your labels win, just. The flatmate puts a little label on their own door: 'DEFEATED'.",
            "mild_failure": "Your flatmate has a better label maker. Theirs does fancy letters. You can't compete.",
            "failure": "The flat is now 90% labels. Even the labels have labels. Nobody can find the toilet.",
            "critical_failure": "The labels catch fire from an overheated label maker. The firefighters arrive and label the flat 'DO NOT ENTER'.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Hold a flat meeting",
            "description": "Agenda. Biscuits. Calm voices.",
            "critical_success": "The meeting is a triumph. You agree on everything and your flatmate labels the biscuits 'OURS'. It's beautiful.",
            "success": "You talk it through calmly. The labels come down, apart from one on the milk, which is fair.",
            "mild_success": "You agree on fewer labels. The flatmate keeps a few 'for emotional reasons'.",
            "mild_failure": "Your flatmate brings notes, a laminated plan and a little wooden hammer. It's their meeting now.",
            "failure": "The meeting goes on for five hours. Somebody labels you 'LATE FOR WORK'.",
            "critical_failure": "The meeting ends with your flatmate labelling the whole of the sofa 'NOT YOURS'. You sit on the floor.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "failure": "The meeting goes on for five hours. Somebody labels you 'LATE WITH THE BINS'.",
                }
            ],
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "social": "+S"},
        },
        {
            "label": "Hide the label maker",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_flat_of_your_own",
                                "option": "make_peace_with_derek",
                                "outcome": "win",
                                "within_days": 30,
                            }
                        ]
                    },
                    "success": "You hide it under Derek. Your flatmate would never disturb Derek. Peace returns.",
                    "failure": "Derek gives it up for a new hat. Your flatmate labels you 'THIEF'.",
                },
            ],
            "description": "In the freezer. Under the peas.",
            "critical_success": "Without the label maker, your flatmate relaxes. They take up baking instead. The flat smells wonderful.",
            "success": "Your flatmate searches for a week, then gives up. Peace returns.",
            "mild_success": "Your flatmate finds it, but it's frozen solid and only prints 'BRR'.",
            "mild_failure": "Your flatmate buys a new label maker. And a spare. And a backup spare.",
            "failure": "Your flatmate finds it and labels you 'THIEF'. It's on your coat. You don't notice for a day.",
            "critical_failure": "Your flatmate finds it, then the peas, then your secret chocolate stash. They label everything as evidence.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Embrace the labels",
            "description": "Live a labelled life.",
            "critical_success": "Life is easier when everything is labelled. You find your keys every morning. You've never been so organised.",
            "success": "You get used to it. Actually, it's quite handy. Your flatmate is delighted.",
            "mild_success": "It's fine, though the label on your toothbrush is starting to taste of plastic.",
            "mild_failure": "Your flatmate labels your visitor 'GUEST — 1 NIGHT ONLY'. Your visitor reads it.",
            "failure": "Your flatmate starts labelling your thoughts. Out loud. All day.",
            "critical_failure": "You stop being able to recognise anything without a label. Your mum comes round and you ask her name.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "intelligence": "+S"},
        },
    ],
}
