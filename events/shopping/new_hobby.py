# A New Hobby

EVENT = {
    "id": "shop_new_hobby",
    # A shop shelf: never the day's event, its options are sold by /shop.
    "shop": True,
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
            "description": "A new you, in any month of the year.",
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
            "failure_sets": {"flags": ["item_gym"]},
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
            "failure_sets": {"flags": ["item_season_ticket"]},
        },
        {
            "label": "Fit a fancy kitchen",
            "description": "Because you're really into cooking now.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_baker_borrowing",
                                "outcome": "win",
                                "option": "offer_to_help_bake_it",
                            },
                        ],
                    },
                    "success": "Number 14 comes to inspect the oven and approves. You can now make a sponge cake as good as anyone's.",
                    "failure": "The kitchen arrives bright mustard. Number 14 says nothing has ever risen in a mustard kitchen. It's yours.",
                },
            ],
            "critical_success": "The showroom model is on clearance, copper pans included. Your new fancy kitchen gleams, and your first soufflé rises like a hot-air balloon.",
            "success": "Your fancy kitchen has an island, a tap that does sparkling water and a drawer that closes itself. You cook a risotto and weep with pride.",
            "mild_success": "The kitchen is gorgeous, but the oven has 47 settings and you only understand 'off'. You make excellent toast.",
            "mild_failure": "Your fancy kitchen is fitted, but the fridge door opens into the oven door. You cook every meal in a narrow sideways shuffle.",
            "failure": "The kitchen arrives in the wrong colour: a very bright mustard yellow. It's yours. All your food now looks a bit yellow and ill.",
            "critical_failure": "The fitters install your fancy kitchen upside down. The cupboards are on the floor and the sink drains upwards. It's yours, and it's very fancy.",
            "conditions": {"flags": ["-item_kitchen"]},
            "checks": {"money": 1, "intelligence": 1},
            "effects": {"money": "-XL", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["item_kitchen"]},
            "failure_sets": {"flags": ["item_kitchen"]},
        },
    ],
}
