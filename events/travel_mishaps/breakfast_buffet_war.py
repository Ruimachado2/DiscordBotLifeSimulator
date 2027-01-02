# The Breakfast Buffet

EVENT = {
    "id": "travel_breakfast_buffet_war",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Breakfast Buffet",
    "description": (
        "The hotel says breakfast ends at ten. At 9:58 you are standing in front of the last sausage in the building. A man in a dressing gown is standing on the other side, holding the other tongs.\n\n"
        "Neither of you speaks. A toaster pings somewhere. This is it."
    ),
    "options": [
        {
            "label": "Snatch the sausage",
            "description": "Fast hands win breakfast.",
            "critical_success": "You take the sausage, a hash brown and the last croissant in one move. The hotel claps and the manager gives you a voucher.",
            "success": "The sausage is yours. The man in the dressing gown nods. He doesn't like it, but he respects you.",
            "mild_success": "You split the sausage with a butter knife. It is awkward, but you both leave with half a breakfast.",
            "mild_failure": "You grab the sausage but it slips off the tongs and lands in the beans. Neither of you wants it now.",
            "failure": "The man is faster. You have a plate of cold toast and a quiet sense of shame.",
            "critical_failure": "You knock the tongs into the scrambled eggs and a waiter has to close the buffet while you apologise.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "health": "+XS", "stress": "+XS"},
            "money_gained": {"critical_success": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "food_cheese_board_standoff",
                                "option": "take_it_with_confidence",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The hand that took the last brie does not hesitate. The dressing gown nods with respect.",
                }
            ],
        },
        {
            "label": "Offer to share",
            "conduct": "kind",
            "description": "Polite, but you'll still be hungry.",
            "critical_success": "The man turns out to be a retired chef. He cooks you both a proper breakfast in the hotel kitchen and you both cry a little.",
            "success": "You halve the sausage and the man gives you his jam. You sit together and talk about the weather.",
            "mild_success": "You share, though you suspect his half is larger. You eat in polite silence.",
            "mild_failure": "He accepts the sausage and leaves without a word. You eat the garnish.",
            "failure": "He says 'no thanks' and eats the whole sausage in front of you, slowly.",
            "critical_failure": "He shares his half with the whole table and you end up with the parsley.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "travel_sunbed_dawn_raid", "option": "join_the_raid"}
                        ]
                    },
                    "success": "It's a veteran of the dawn sunbed raid. Comrades don't fight over a sausage: you halve it and he gives you his jam.",
                    "failure": "He remembers you from the sunbed raid, and which lounger you took. He eats the whole sausage, slowly.",
                }
            ],
        },
        {
            "label": "Order a cooked breakfast",
            "description": "It is eleven pounds. But you do get a whole plate.",
            "critical_success": "The cooked breakfast is the best of your life, and the waiter brings extra toast to take with you.",
            "success": "The breakfast is hot, the egg is runny and you leave feeling like a king.",
            "mild_success": "The breakfast is fine, but you wait twenty minutes. Still, it's warm.",
            "mild_failure": "The egg is raw, the bacon is burnt and the waiter looks at you like it is your fault.",
            "failure": "They are out of sausages, so you pay eleven pounds for beans and mushrooms.",
            "critical_failure": "They bring you the bill for the whole table behind you and you are too polite to argue.",
            "checks": {"money": 1},
            "effects": {"happiness": "+M", "health": "+XS", "money": "-S"},
        },
        {
            "label": "Pocket three bread rolls",
            "description": "For later. Wrapped in a napkin.",
            "critical_success": "The rolls are fresh, the napkin is clean and nobody sees a thing. You have lunch, tea and a quiet smile.",
            "success": "The rolls are in your coat and you are away. A little smug, a lot fed.",
            "mild_success": "One roll falls out in the lift but two make it. A fair haul.",
            "mild_failure": "The rolls crumble in your pocket and you have a coat full of crumbs.",
            "failure": "A member of staff notices and says 'enjoy your rolls' in a voice that doesn't mean it at all.",
            "critical_failure": "The rolls are still hot and your pocket has a grease stain the size of a dinner plate.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+XS", "happiness": "+S", "stress": "+XS"},
        },
        {
            "label": "Stare him down",
            "description": "You have won staring contests with tougher ones. A gull, for a start.",
            "conditions": {
                "happened": [
                    {"event": "sea_gull_remembers", "option": "stare_it_down", "outcome": "win"}
                ]
            },
            "critical_success": "He sets down the tongs, bows and brings you his own toast as well.",
            "success": "He blinks. The sausage is yours.",
            "mild_success": "You both blink and halve it.",
            "mild_failure": "You blink first. This is harder than staring at a gull.",
            "failure": "He has clearly also met a gull.",
            "critical_failure": "You stare until breakfast is cleared away, sausage and all.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
