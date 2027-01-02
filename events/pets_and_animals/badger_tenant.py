# The Badger in the Shed

EVENT = {
    "id": "pet_badger_tenant",
    "title": "The Badger in the Shed",
    "description": (
        "A badger has moved into your garden shed. It has put up net curtains, hung a little 'Home Sweet Home' sign and installed a doorbell. When you knock, it answers wearing your old cardigan.\n\nIt slides a piece of paper under the door. It's a rent agreement."
    ),
    "stages": ["adult", "senior"],
    "options": [
        {
            "label": "Sign the agreement",
            "description": "Rent is rent. Even in acorns.",
            "critical_success": "The badger turns out to be the perfect tenant: it digs your garden, eats your slugs and pays rent in truffles worth a fortune.",
            "success": "The badger is a quiet, tidy tenant. Every month it leaves a small pile of acorns and a polite note.",
            "mild_success": "A decent tenant, though it holds loud parties on full moons.",
            "mild_failure": "The badger pays rent in worms. You aren't sure what to do with them.",
            "failure": "The badger stops paying rent after a week and says the shed is its own now.",
            "critical_failure": "The badger rents out the shed to forty other badgers. The garden is now a badger city.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "money": "+S"},
        },
        {
            "label": "Make it leave",
            "key": "evict_it",
            "conduct": "selfish",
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
                    "success": "You sit in the shed's only chair first and don't budge. The badger knows when it's beaten and packs.",
                },
            ],
            "description": "Your shed, your rules.",
            "critical_success": "The badger leaves with dignity, shakes your hand and gives you back your cardigan, freshly washed.",
            "success": "After a firm talk, the badger packs its tiny suitcase and moves out. The shed is yours again.",
            "mild_success": "It leaves, but takes the lawnmower with it.",
            "mild_failure": "The badger refuses to leave and growls at you through the letterbox.",
            "failure": "The badger defends its home with tooth and claw. You lose, badly.",
            "critical_failure": "The badger comes out swinging a garden rake. You don't stand a chance.",
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"stress": "-M", "happiness": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Served an eviction notice on a badger in person",
            "money_lost": {"mild_success": "-M"},
        },
        {
            "label": "Move into the shed with it",
            "description": "It looks cosier than the house, honestly.",
            "critical_success": "You and the badger become best friends and housemates. You've never been so relaxed. It digs up a box of old gold coins under the floor and shares them with you.",
            "success": "A cosy week in the shed. The badger makes excellent cocoa and tells great stories.",
            "mild_success": "It's lovely, though the badger snores and smells strongly of soil.",
            "mild_failure": "The badger keeps you up all night digging. You get no sleep and a lot of dirt.",
            "failure": "The neighbours see you sleeping in a shed with a badger. They call your family.",
            "critical_failure_effects": {"happiness": -20, "stress": 25},
            "critical_failure": "The badger locks you out of the shed AND the house. It has your keys now.",
            "critical_success_sets": {"flags": ["best_friend"], "friend_name": "Badger"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "You and the badger become firm friends and housemates. You've never been so relaxed. It digs up a box of old gold coins under the floor and shares them with you.",
                }
            ],
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+M"},
            "money_gained": {"critical_success": "+XL"},
        },
        {
            "label": "Call the council",
            "description": "There must be a form for this.",
            "critical_success": "The council send an expert who moves the badger to a fancy badger home. They also fix your fence for free.",
            "success": "The council sort it out within the week. The badger moves on peacefully.",
            "mild_success": "The council send a form. It takes a month, but it gets done.",
            "mild_failure": "The council say the badger is protected and you need to provide it with central heating.",
            "failure": "The council fine you for 'harassing a protected tenant'.",
            "critical_failure": "The badger is elected to the council. Your application is personally rejected.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "intelligence": "+S", "money": "-S"},
            "standing": {"critical_failure": {"council": "-1"}, "failure": {"council": "-1"}},
        },
    ],
}
