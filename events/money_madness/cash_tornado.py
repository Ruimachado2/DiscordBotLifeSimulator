# The Cash Tornado

EVENT = {
    "id": "money_cash_tornado",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Cash Tornado",
    "description": (
        "A freak weather event has picked up the contents of the bank's vault and is now "
        "spinning through your street as a tornado of banknotes. Twenties flutter past the "
        "window. A pensioner across the road is chasing a fifty with a fishing net.\n\n"
        "The weather presenter on telly has just said 'well, I've never seen that before'."
    ),
    "options": [
        {
            "label": "Hold out a butterfly net",
            "description": "Stand on the doorstep and let money come to you.",
            "critical_success": "The wind shifts and blows a perfect bundle of notes straight into your net. You've never seen so much cash.",
            "success": "You catch a nice handful of notes without moving an inch. A good day's fishing.",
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
        },
        {
            "label": "Organise the street to collect it",
            "description": "Many hands make light money.",
            "critical_success": "Your street works as one and gathers a fortune, which you split fairly. You're voted Neighbour of the Year.",
            "success": "The street forms a human chain and gathers a big pile. Everyone gets a share and a cup of tea.",
            "mild_success": "Everyone gathers a bit. The bloke at number 9 gathers rather a lot and won't make eye contact.",
            "mild_failure": "The street argues about how to share it. While you argue, the wind takes the lot.",
            "failure": "A full-scale street brawl breaks out over a single fifty. You're hit with a garden gnome.",
            "critical_failure": "The neighbours blame you for everything, including the tornado. You're not invited to the street party.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "social": "+M"},
            "failure_effects": {"health": "-S", "social": "-S"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Run into the middle of it",
            "description": "That's where the big notes are.",
            "critical_success": "You stand in the eye of the tornado as money rains down around you like confetti. You stuff your pockets and walk out a rich person.",
            "success": "You dive into the swirl and come out clutching fistfuls of cash. Your hair will never be the same.",
            "mild_success": "You grab a few notes before the wind spits you out into a hedge. Still worth it.",
            "mild_failure": "You spin round for a while, grab nothing and come out dizzy enough to be sick in a bin.",
            "failure": "The tornado lifts you up and drops you on the bus shelter roof. A crowd watches you get down.",
            "critical_failure": "The tornado takes you along with the money. You're both found later, three counties away.",
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"money": "+L", "happiness": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Swept up in a twister of twenty-pound notes",
        },
    ],
}
