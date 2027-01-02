# The geese catch up (data/wanted.py). Drawn only while wanted.

EVENT = {
    "id": "ambush_geese",
    "title": "They Found You",
    "description": (
        "AMBUSH. You step out of the front door and freeze. There are geese on every "
        "parked car. Geese on the wall. Geese on the roof. A very large goose with a scar "
        "over one eye stands in the middle of the path.\n\n"
        "It honks once. Every goose turns to look at you."
    ),
    "ambush": "geese",
    "no_tokens": True,
    "options": [
        {
            "label": "Pay them in bread",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wanted_bread_of_the_geese",
                                "option": "grab_the_bread_and_run",
                            }
                        ]
                    },
                    "success": "Twelve loaves, seeded, the very same brand. The scarred goose checks the seeds, nods, and says you're even now. You're no longer wanted.",
                    "failure": "Seeded bread, to say sorry. They take it, and your sandwich and your hat too, to teach you a lesson. You're no longer wanted, but you're cold.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_geese_on_pitch_four",
                                "option": "offer_them_the_pitch",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "They remember who gave up the pitch, take a few loaves just to be polite and stop the hunt.",
                },
            ],
            "description": "A loaf for every goose. Maybe two.",
            "critical_success": "You hand out the finest sourdough in town. The scarred goose accepts it, honks once and leaves. The debt is paid and you're no longer wanted.",
            "success": "Twelve loaves later, the geese waddle away satisfied. You're no longer wanted.",
            "mild_success": "It takes the whole bakery's stock, but the geese accept. You're no longer wanted.",
            "mild_failure": "They take the bread, then a little bite of you as extra payment. You're no longer wanted, though.",
            "failure": "They take the bread and your sandwich and your hat. You're no longer wanted, but you're cold.",
            "critical_failure": "The bakery runs out of bread. You have to buy it at the posh deli for a fortune. You're no longer wanted.",
            "difficulty": "easy",
            "checks": {"social": 1},
            "effects": {"money": "-M", "stress": "-M"},
            "failure_effects": {"health": -15},
            "standing": {
                "mild_success": {"geese": "+1"},
                "success": {"geese": "+1"},
                "critical_success": {"geese": "+2"},
            },
            "sets": {"flags": ["-wanted_geese"]},
            "failure_sets": {"flags": ["-wanted_geese"]},
            "critical_failure_effects": {"money": -90},
        },
        {
            "label": "Challenge the scarred goose to a fight",
            "key": "challenge_the_scarred_goose_to_single_combat",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "admin_census_goose", "option": "fight_the_goose"}]
                    },
                    "success": "You've fought a goose with a clipboard. This one hasn't even got an ID card. You win a long, silly wrestle and they leave you a crown of pondweed.",
                    "failure": "The census goose has told them how you fight. The scarred goose wins, then the others join in.",
                }
            ],
            "description": "You and him. Just the two of you.",
            "critical_success": "You stare the scarred goose down until he bows. The geese crown you their king with a ring of pondweed. You're no longer wanted: you're in charge.",
            "success": "You win a long, silly wrestle. The geese leave you alone for ever, and leave you a crown of pondweed.",
            "mild_success": "It's close, but the goose gives up first. The geese leave you be, and the crown is yours.",
            "mild_failure": "The goose wins. It's not even close.",
            "failure": "The goose wins, then the other geese join in.",
            "critical_failure": "Nobody has ever been this badly beaten by a goose.",
            "difficulty": "hard",
            "checks": {"health": 1, "fitness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": -25},
            "standing": {
                "mild_success": {"geese": "+1"},
                "success": {"geese": "+1"},
                "critical_success": {"geese": "+2"},
            },
            "sets": {"flags": ["-wanted_geese", "item_goose_crown"]},
            "deadly": "Lost single combat with a goose",
        },
        {
            "label": "Run for the car",
            "description": "It's ten metres away. There's a goose on it.",
            "conditions": {"flags": ["item_car"]},
            "critical_success": "You dive in, start the engine and drive off with a goose still on the roof, honking in defeat. They'll be back.",
            "success": "You make it to the car and lock the doors. They give up eventually. They'll be back.",
            "mild_success": "You get in with only a couple of bites. They'll be back.",
            "mild_failure": "The goose on the car won't move. You sit in the driver's seat, trapped, for two hours.",
            "failure": "They chase you round the car four times before you make it in, bleeding a bit.",
            "critical_failure": "You lock yourself out of the car. The geese are delighted.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-M"},
            "standing": {"critical_success": {"geese": "-1"}},
        },
        {
            "label": "Honk back",
            "description": "Speak their language.",
            "critical_success": "Your honk is perfect. The geese go quiet, then honk back with respect. It's over. You're no longer wanted.",
            "success": "You honk. They honk. Something is agreed. They leave, and you're no longer wanted.",
            "mild_success": "Your honk confuses them into making peace. They wander off, muttering. You're no longer wanted.",
            "mild_failure": "Your honk is an insult in goose. It was a bad idea.",
            "failure": "You honk. A neighbour films you. The geese bite you anyway.",
            "critical_failure": "Your honk calls in a second flock from the next town.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": -15, "social": "-S"},
            "standing": {
                "critical_failure": {"geese": "-1"},
                "failure": {"geese": "-1"},
                "mild_failure": {"geese": "-1"},
                "success": {"geese": "+1"},
                "critical_success": {"geese": "+2"},
            },
            "sets": {"flags": ["-wanted_geese"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "post_geese_in_the_queue",
                                "option": "offer_to_translate",
                                "outcome": "big_win",
                            },
                        ],
                    },
                    "success": "The scarred goose recognises the voice from the post office. A short word about insurance and they go.",
                    "failure": "You try your post office honk. It was for parcels only. The geese bite you anyway.",
                },
            ],
        },
        {
            "label": "Bake them a peace loaf",
            "description": "A master baker's finest, big as a sofa.",
            "conditions": {"experiences": ["master_baker"]},
            "critical_success": "The scarred goose takes one bite and closes his eye for a long time. All is forgiven, and you're no longer wanted.",
            "success": "The loaf is carried away by twenty geese, very solemnly. You're no longer wanted.",
            "mild_success": "They find the crust a bit hard, but accept it. You're no longer wanted.",
            "mild_failure": "They eat the loaf, then chase you to the end of the road for seconds. You're no longer wanted, though.",
            "failure": "The loaf is still in the oven. The geese eat the raw dough instead, decide that will do and leave. You're no longer wanted.",
            "critical_failure": "You show them the loaf very proudly. By pure accident it's shaped like a goose. They take it away for a funeral and, somehow, say you're even now. You're no longer wanted.",
            "difficulty": "easy",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-L", "happiness": "+S"},
            "standing": {"success": {"geese": "+1"}, "critical_success": {"geese": "+2"}},
            "sets": {"flags": ["-wanted_geese"]},
            "failure_sets": {"flags": ["-wanted_geese"]},
        },
        {
            "label": "Let Pib get the door",
            "description": "He's been really wanting visitors.",
            "critical_failure": "Pib tells the scarred goose where you keep everything, then offers to hold the bread bin while they look.",
            "failure": "Pib invites the scarred goose in for tea and shows them your bedroom. They'll be back, and they know the way.",
            "mild_failure": "Pib puts the kettle on. The scarred goose stays for three hours and leaves a note of what's still owing.",
            "mild_success": "Pib talks so long about his mum that the scarred goose gives up, just to get away. You're no longer wanted.",
            "success": "Pib serves tea so dreadful that the scarred goose signs anything to be excused from a second cup. You're no longer wanted.",
            "critical_success": "Pib and the scarred goose get on very well and swap addresses. It was all a misunderstanding, apparently. You're no longer wanted.",
            "conditions": {
                "flags": ["demon_haunting"],
            },
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "standing": {"critical_success": {"geese": "+1"}},
            "sets": {
                "flags": ["-wanted_geese"],
            },
        },
        {
            "label": "Make a getaway in the car",
            "description": "Keys, coat, go. It won't stop them for long.",
            "critical_failure": "You reverse into the geese and then into your own gatepost.",
            "failure": "It won't start. The geese helpfully wait, then surround you.",
            "mild_failure": "You get to the end of the road and meet the geese coming the other way.",
            "mild_success": "You get away, the long way round, with the handbrake on.",
            "success": "You drive off round the corner while the geese are still looking for their glasses.",
            "critical_success": "A getaway so smooth that you stop for chips on the way. You've never felt so alive.",
            "conditions": {
                "flags": ["item_car"],
                "experiences": ["driving"],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-S",
                "stress": 20,
            },
            "standing": {"critical_failure": {"geese": "-2"}},
        },
    ],
}
