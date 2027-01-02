# Meet the Parents

EVENT = {
    "id": "rel_meet_the_parents",
    "conditions": {"partner": "dating"},
    "once": True,
    "weight": 2,
    "title": "Meet the Parents",
    "description": (
        "It's time to meet {partner}'s parents. On the drive over, "
        "{partner} mentions that their parents are 'quite into' "
        "competitive ballroom dancing.\n\n"
        "When you arrive, there is a dance floor where the living room "
        "should be. Both parents are in sequins. They are already "
        "warming up."
    ),
    "options": [
        {
            "label": "Join the dance-off",
            "description": "How hard can a foxtrot be?",
            "critical_success": "You win the dance-off with a quickstep so beautiful their dad retires on the spot and hands you his sequinned jacket. You're the heir now.",
            "success": "You are a natural. Their mum weeps. Their dad gives you his lucky fancy waist sash. You are family now.",
            "mild_success": "You hold your own, apart from a dip that ends with their mum's heel in your shoe. They call you 'promising'. From them, that's love.",
            "mild_failure": "You survive the foxtrot, but tread on their dad's foot eleven times. Their dad keeps a tally on the fridge.",
            "failure": "You foxtrot directly into the trophy cabinet. Forty years of glitter-covered memories are on the floor.",
            "critical_failure": "You spin so fast you fly through the patio doors and into the pond. Their mum scores you a two. For the splash.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "rel_roller_disco_vows", "option": "embrace_it_and_skate"}
                        ]
                    },
                    "critical_success": "Your own parents' roller disco finally pays off. You do the whole routine without skates and their mum has to lie down. You are family now.",
                    "success": "Anyone who survived their parents' roller disco vows can survive this. Their dad gives you his lucky fancy waist sash.",
                    "mild_failure": "Your body remembers roller skates you aren't wearing, and you slide into the umbrella stand.",
                }
            ],
            "checks": {"health": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M", "stress": "+S"},
            "failure_effects": {"happiness": "-M", "stress": 20},
            "critical_failure_sets": {"flags": ["mood_soggy"]},
        },
        {
            "label": "Bring an impressive gift",
            "description": "A crystal vase. Expensive. Tasteful.",
            "critical_success": "They adore the vase. By dessert they've filled it with sequins and booked you a seat at their next competition.",
            "success": "They love it. It goes straight on the mantelpiece, next to a photo of you they've already framed.",
            "mild_success": "They like the vase, but they already own one exactly the same. Now they have a pair. They say it's 'very symmetrical'.",
            "mild_failure": "You drop the vase on the doorstep. They're very nice about it and glue it back together. It sits on the mantelpiece, leaking.",
            "failure": "They're allergic to crystal. You didn't know that was possible. Neither did the doctor.",
            "critical_failure": "The vase is identical to the trophy they lost last year to their arch-rivals. Their dad has to lie down in a darkened room.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"money": "-S", "social": "+M", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wait_lemon_tart",
                                "option": "follow_it_to_the_letter",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You bring the lemon tart from the waiting room recipe. It goes in the middle of the table, next to a photo of you they've already framed.",
                },
            ],
        },
        {
            "label": "Talk about anything but dancing",
            "description": "Surely they have other interests.",
            "critical_success": "Their mum loves gardening, their dad loves trains, and nobody mentions dancing all night. {partner} has never seen them so relaxed.",
            "success": "Turns out their dad also loves model trains. You spend the whole evening in the loft. {partner} is thrilled.",
            "mild_success": "You find one topic that isn't dancing: tap water. You discuss it for an hour. {partner} squeezes your hand under the table anyway.",
            "mild_failure": "You steer them onto football, and they explain which footballers have the best footwork. You lose the evening to the tango.",
            "failure": "Every topic leads back to dancing. Weather? Dancing. Politics? Dancing. You leave knowing the history of the cha-cha.",
            "critical_failure": "You admit you can't dance. The room goes silent. Their mum puts on a record and says 'we can fix that'. Lessons start at six.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "intelligence": "+S"},
        },
        {
            "label": "Fake a sprained ankle",
            "conduct": "shifty",
            "description": "Can't dance if you're injured.",
            "critical_success": "They wrap your ankle, feed you cake and let you judge the dance-off from the sofa. You're invited back every Sunday.",
            "success": "They fuss over you all evening with ice packs and cake. Honestly, it's lovely.",
            "mild_success": "They fuss over you with ice packs and cake, but now you have to limp on every visit. Possibly forever.",
            "mild_failure": "Their mum gently feels your ankle and says nothing, which is worse. {partner} ends things kindly in the car, but they do end it.",
            "failure": "Their mum is a physiotherapist. She knows. She tells {partner}, who ends things on the very quiet drive home.",
            "critical_failure": "Their mum puts your perfectly healthy ankle in a cast as a lesson. {partner} dumps you in the car park. You hop home.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-M", "happiness": "-S"},
            "failure_sets": {"partner": "single"},
            "critical_failure_sets": {"flags": ["mood_heartbroken"]},
        },
        {
            "label": "Juggle their trophies",
            "description": "Ballroom is nothing. Watch this.",
            "conditions": {"experiences": ["juggling"]},
            "critical_success": "Six trophies in the air from a unicycle, in time to a tango. Their parents rise in sequins, weeping, and insist you are family now.",
            "success": "Not one trophy touches the floor. {partner}'s parents have never seen anything like it and put your photo by the glitterball.",
            "mild_success": "You drop only the smallest one, which nobody liked.",
            "mild_failure": "A trophy clips the glitterball. There is a tense pause while it swings.",
            "failure": "Forty years of ballroom history hits the floor in four seconds.",
            "critical_failure": "The unicycle goes through the dance floor, and you with it. {partner}'s mum calls a taxi.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "social": "+M"},
        },
    ],
}
