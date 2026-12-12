# A New Hobby

EVENT = {
    "id": "shop_new_hobby",
    "conditions": {"money": {"min": 150}},
    "weight": 0.6,
    "title": "A New Hobby",
    "description": (
        "You have decided you need a hobby. Not a small one. A hobby with "
        "equipment, commitment and a receipt.\n\n"
        "Three shiny new versions of you are on offer. Each comes with a "
        "price tag."
    ),
    "options": [
        {
            "label": "Join the gym",
            "description": "New year, new you, any month.",
            "critical_success": "You sign up on a two-for-one day and the personal trainer adopts you as a project. You're a gym member now, and your muscles have muscles.",
            "success": "You join the gym and actually go. Twice a week! The receptionist knows your name and says it with respect.",
            "mild_success": "You join the gym and mostly use the sauna. It counts. Your membership card says so.",
            "mild_failure": "You join the gym, but every machine has a regular who glares at you. You mainly stretch near the water fountain.",
            "failure": "You join the gym and pull a muscle in the car park. Your membership card is now a very expensive bookmark.",
            "critical_failure": "You sign a gym contract so long it will outlive you. On day one, the rowing machine wins. You're a member, sadly.",
            "conditions": {"flags": ["-item_gym"]},
            "checks": {"health": 1},
            "effects": {"money": "-S", "health": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["item_gym"]},
            "failure_sets": {"flags": ["item_gym"]}
        },
        {
            "label": "Season ticket for the local team",
            "description": "Hope, pies and shouting.",
            "critical_success": "You get the last cheap seat, right behind the mascot. The team wins its first game in a decade and the whole stand hugs you. Season ticket holder for life.",
            "success": "Your season ticket gets you a good seat, a scarf and a group of strangers who now feel like family.",
            "mild_success": "Your seat has a perfect view of a pillar. You still sing every song, mostly at the pillar.",
            "mild_failure": "You buy the season ticket and the team loses every game. You know all the songs. They're mostly apologies.",
            "failure": "Your season ticket seat is next to the drummer. Every match, for the whole season. You can now only hear in rhythm.",
            "critical_failure": "You buy a season ticket for the wrong team. Their stadium is three hours away and their mascot is a turnip. You own it now. Go Turnips.",
            "conditions": {"flags": ["-item_season_ticket"]},
            "checks": {"social": 1},
            "effects": {"money": "-M", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["item_season_ticket"]},
            "failure_sets": {"flags": ["item_season_ticket"]}
        },
        {
            "label": "Fit a fancy kitchen",
            "description": "For your cooking phase.",
            "critical_success": "The showroom model is on clearance, copper pans included. Your new fancy kitchen gleams, and your first soufflé rises like a hot-air balloon.",
            "success": "Your fancy kitchen has an island, a tap that does sparkling water and a drawer that closes itself. You cook a risotto and weep with pride.",
            "mild_success": "The kitchen is gorgeous, but the oven has 47 settings and you only understand 'off'. You make excellent toast.",
            "mild_failure": "Your fancy kitchen is fitted, but the fridge door opens into the oven door. You cook every meal in a narrow sideways shuffle.",
            "failure": "The kitchen arrives in the wrong colour: a bright, insistent mustard. It's yours. Every meal now looks slightly jaundiced.",
            "critical_failure": "The fitters install your fancy kitchen upside down. The cupboards are on the floor and the sink drains upwards. It's yours, and it's very fancy.",
            "conditions": {"flags": ["-item_kitchen"]},
            "checks": {"money": 1, "intelligence": 1},
            "effects": {"money": "-XL", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["item_kitchen"]},
            "failure_sets": {"flags": ["item_kitchen"]}
        },
        {
            "label": "Save the money",
            "description": "Your hobby is now saving.",
            "critical_success": "You realise that not spending money is its own hobby, and you are a natural. Your bank manager sends a fruit basket.",
            "success": "You keep the money and take up walking, which is free. You feel thrifty and serene.",
            "mild_success": "You save the money but buy a hobby magazine to read about hobbies. It's a start.",
            "mild_failure": "You save the money and spend your evenings wondering who you could have been. Possibly a baker.",
            "failure": "You save the money and take up staring out of the window. You're not very good at it.",
            "critical_failure": "You save the money so hard your new hobby becomes counting it. Twice a day. It's always the same amount.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"}
        },
        {
            "label": "Try free taster sessions",
            "description": "Every hobby, none of the commitment.",
            "critical_success": "You try yoga, pottery, salsa and fencing in one week, all for free. Everyone wants you back. You're a hobby celebrity.",
            "success": "You spend a week at free taster sessions and make three new friends, a clay pot and one questionable dance move.",
            "mild_success": "The taster sessions are fun, though you're now on twelve mailing lists. One is for llama trekking.",
            "mild_failure": "Your free pottery taster ends with a bowl that looks like a sad hat. The instructor says it has 'character'.",
            "failure": "At the free salsa taster, you step on everyone's feet in the room, including the instructor's, twice.",
            "critical_failure": "You get banned from three free taster sessions in one week. The fencing club has your photo by the door.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"}
        }
    ]
}
