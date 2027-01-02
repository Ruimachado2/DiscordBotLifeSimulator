# Tea Tray Sledging

EVENT = {
    "id": "dare_tea_tray_sledge",
    "stages": ["teen", "young_adult", "adult"],
    "season": "winter",
    "title": "Tea Tray Sledging",
    "description": (
        "It has snowed. Properly. The hill behind the church is white, empty and "
        "very slightly too steep, and the only thing you have to sit on is the "
        "church hall's best tea tray, borrowed without anyone's knowledge.\n\n"
        "A row of children are watching to see what you do."
    ),
    "options": [
        {
            "label": "Sit on the tray and go",
            "description": "Elbows in. Eyes shut.",
            "critical_success": "You fly down the entire hill in a perfect line and stop gently at the church gate. The children name the run after you.",
            "success": "A brilliant, fast, spinning run. You arrive at the bottom upright, red-cheeked and delighted.",
            "mild_success": "A bumpy run with one spin. You stop in a drift, laughing, with snow in every pocket.",
            "mild_failure": "The tray flips over halfway and you slide the rest on your front. The children are very kind about it.",
            "failure": "You hit a molehill and the tray shoots off alone. You walk down the hill looking for it, with dignity.",
            "critical_failure": "You and the tray hit the vicar's snowman at full speed. It had been built round a stone bird bath. The snowman wins, and the vicar is very quiet at your funeral.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+L", "stress": "-S"},
            "failure_effects": {"health": -15},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_field_becomes_lake",
                                "option": "dig_a_trench",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You know slopes the way you know drains, and arrive upright, red-cheeked and delighted.",
                },
            ],
            "deadly": "Flattened by a very good snowman",
        },
        {
            "label": "Wax the tray first",
            "description": "A candle, a rag, some nerve.",
            "critical_success": "The wax makes it supersonic. You break a hill record nobody knew existed, and the children carry you home on their shoulders.",
            "success": "The tray glides like a dream and you reach the bottom in record time. The children demand a go.",
            "mild_success": "The wax helps a bit, and your trousers get ruined, which is a fair trade.",
            "mild_failure": "You use too much wax and spend five minutes sitting on the start line sliding backwards.",
            "failure": "The tray is so slippery you cannot sit on it at all. You fall off six times and politely give up.",
            "critical_failure": "The tray is so fast it leaves the hill, crosses the road and ends up through the bakery's window. The baker sends you the glazier's bill.",
            "checks": {"intelligence": 1},
            "money_lost": {"mild_success": "-XS", "critical_failure": -180},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Return the tray to the hall",
            "conduct": "honest",
            "description": "Doing the right thing, in the snow.",
            "critical_success": "The hall committee finds you returning it, is deeply moved and offers you a lifetime of free tea.",
            "success": "You put the tray back and nobody ever knows. You feel unusually good about yourself.",
            "mild_success": "You return it, slightly dented. You hope nobody notices and, mostly, nobody does.",
            "mild_failure": "The hall is locked, so you leave it on the doorstep with a note that you instantly regret writing.",
            "failure": "You are spotted carrying it and have to explain, at length, to someone called Marjorie.",
            "critical_failure": "You slip on the church steps and the tray clangs like a gong for the whole of choir practice.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "+S"},
        },
        {
            "label": "Build a ramp for the children",
            "description": "Snow engineering.",
            "critical_success": "The ramp is a work of genius and the children make you Chief Engineer. A grandmother brings you a hot chocolate.",
            "success": "A sturdy, smooth ramp, and a very fun hour. Everyone goes home soaked and thrilled.",
            "mild_success": "The ramp is a bit lumpy, but the children like lumpy. You are quite proud.",
            "mild_failure": "The ramp collapses on the first run. The first child laughs so hard they cannot move.",
            "failure": "The ramp points the wrong way and sends everyone into the bush. The bush takes it well.",
            "critical_failure": "The ramp works too well. A child sails over the hedge and lands in a neighbour's hot tub. The neighbour stays very calm.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
    ],
}
