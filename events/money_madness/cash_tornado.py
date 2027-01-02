# The Cash Tornado

EVENT = {
    "id": "money_cash_tornado",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Cash Tornado",
    "description": (
        "Strange weather has sucked all the money out of the bank's safe, and now a tornado of banknotes is spinning through your street. Twenty pound notes fly past the window. An old man across the road is chasing a fifty pound note with a fishing net.\n\nThe weather presenter on telly has just said 'well, I've never seen that before'."
    ),
    "options": [
        {
            "label": "Hold out a butterfly net",
            "description": "Stand on the doorstep and let money come to you.",
            "critical_success": "The wind shifts and blows a perfect bundle of notes straight into your net. You've never seen so much cash.",
            "success": "You catch a nice handful of notes without moving an inch. A good result.",
            "mild_success": "You catch a tenner, a crisp packet and a slightly startled pigeon.",
            "mild_failure": "You catch nothing but a parking ticket. It's addressed to you.",
            "failure": "The net blows away with a twenty in it. You watch them both fly over the church.",
            "critical_failure": "You catch a bank statement. It's yours. It's worse than you thought.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"money": "+M", "happiness": "+S"},
        },
        {
            "label": "Return any notes you find",
            "conduct": "honest",
            "description": "It belongs to the bank. Honesty first.",
            "critical_success": "The bank is so impressed by your honesty that they give you a reward and a free account with a nice pen.",
            "success": "You hand back a bag of notes. The bank thanks you with a reward and a lollipop.",
            "mild_success": "The bank says thanks and gives you a branded keyring. It's a nice keyring.",
            "mild_failure": "The bank asks why you're 'a bit short'. You weren't. They count it again. You were right.",
            "failure": "The bank accuses you of stealing the rest. It takes a week of interviews to clear your name.",
            "critical_failure": "The bank charges you a handling fee for returning their money.",
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"money": "+S", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "money_suspicious_refund"}]},
                    "success": "After the business with that mystery refund, you know to get a receipt. The bank thanks you with a reward and a lollipop.",
                    "failure": "The bank looks up your account, finds 'an inconvenience' refund and has a lot of new questions.",
                }
            ],
        },
        {
            "label": "Organise the street to collect it",
            "description": "Many hands make light money.",
            "critical_success": "Your street works as one and collects a fortune, which you share fairly. You are voted Neighbour of the Year.",
            "success": "The street forms a human chain and gathers a big pile. Everyone gets a share and a cup of tea.",
            "mild_success": "Everyone collects a bit. The man at number 9 collects rather a lot and will not look you in the eye.",
            "mild_failure": "The street argues about how to share it. While you argue, the wind takes the lot.",
            "failure": "A huge fight breaks out in the street over one fifty pound note. You're hit with a garden gnome.",
            "critical_failure_effects": {"social": -35},
            "critical_failure": "The neighbours blame you for everything, including the tornado. You're not invited to the street party.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "social": "+M"},
            "failure_effects": {"health": -15, "social": "-S"},
            "standing": {"critical_failure": {"neighbours": "-2"}},
            "sets": {"rep": {"neighbours": "+1"}},
            "text_variants": [
                {
                    "conditions": {"cast": {"neighbour": {"min": 2}}},
                    "success": "{neighbour} takes one end of the human chain and nobody dares pocket a fiver. Everyone gets a share and a cup of tea.",
                    "critical_success": "{neighbour} runs the thing like a harvest festival. The street votes you joint Treasurer and gives you the biggest share.",
                },
                {
                    "conditions": {"cast": {"neighbour": {"max": -2}}},
                    "failure": "{neighbour} starts a rival chain across the road. A brawl breaks out over a single fifty, and a garden gnome finds you.",
                },
            ],
        },
        {
            "label": "Run into the middle of it",
            "description": "That's where the big notes are.",
            "critical_success": "You stand in the middle of the tornado as money rains down around you. You fill your pockets and walk out a rich person.",
            "success": "You dive into the swirl and come out clutching fistfuls of cash. Your hair will never be the same.",
            "mild_success": "You grab a few notes before the wind spits you out into a hedge. Still worth it.",
            "mild_failure": "You spin round for a while, grab nothing and come out dizzy enough to be sick in a bin.",
            "failure": "The tornado lifts you up and drops you on the bus shelter roof. A crowd watches you get down.",
            "critical_failure": "The tornado takes you along with the money. You're both found later, three counties away.",
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"money": "+L", "happiness": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Swept up in a twister of twenty-pound notes",
        },
        {
            "label": "Send up your courier pigeons",
            "description": "They've carried worse.",
            "critical_failure": "The pigeons keep the lot and go abroad for a fortnight. One sends a postcard.",
            "failure": "The pigeons take one look at the tornado and call a meeting.",
            "mild_failure": "They bring back mostly leaflets.",
            "mild_success": "A respectable delivery of fivers, less bread.",
            "success": "Your old birds fly in a neat line and each one brings back a fat pile of notes. Only one bishop is bothered.",
            "critical_success": "They take every note out of the tornado in eight minutes and hand it all to you, because they are loyal.",
            "conditions": {
                "happened": [
                    {
                        "event": "money_get_rich_scheme",
                        "option": "train_pigeons_as_couriers",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"intelligence": 1},
            "effects": {"money": "+L", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
