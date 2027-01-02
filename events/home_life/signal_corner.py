# The One Spot With Signal

EVENT = {
    "id": "home_signal_corner",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The One Spot With Signal",
    "description": (
        "There is exactly one place in the house where your phone gets a "
        "signal: the left corner of the landing, standing on the bottom stair "
        "with your arm raised like a Statue of Liberty.\n\n"
        "Someone important is about to ring. You are in the kitchen."
    ),
    "options": [
        {
            "label": "Take the call on the stair",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_stair_creak_map",
                                "option": "map_the_creaks_properly",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You know which stair is which from your creak map. You do the whole call on the quiet side, perfectly balanced.",
                },
            ],
            "description": "Arm up, back straight, and try not to feel silly.",
            "critical_success": "The call is crystal clear and so good that you hold the pose for forty minutes and walk away with the news you wanted.",
            "success": "You get through the whole call on one leg. It's uncomfortable but worth it, and you feel oddly proud.",
            "mild_success": "You catch most of the call. The rest is a series of 'sorry, you're breaking up' and one very long pause.",
            "mild_failure": "Your arm goes numb mid-sentence and your phone slides down the stairs. The call carries on without you.",
            "failure": "You lose the signal when you sneeze. The other person waits, then hangs up.",
            "critical_failure": "You lose your balance in the middle of a sentence and slide down the stairs on your back. The caller hears all of it.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"stress": "-S", "social": "+S"},
        },
        {
            "label": "Buy a signal booster",
            "description": "A small white box that promises great things.",
            "critical_success": "The booster works so well the neighbours borrow your signal. You get a thank-you card with a bottle of wine.",
            "success": "The booster puts bars in every room. You walk around the house saying 'hello?' just because you can.",
            "mild_success": "The booster gives you signal in the kitchen. The bathroom still has none.",
            "mild_failure": "The booster works but blinks a tiny red light all night. You stare at it from your bed.",
            "failure": "The box works until you plug in the kettle, then all the power cuts out. You have to reset it daily.",
            "critical_failure": "The booster is a fake and does nothing but get warm. You return it, and the shop does not believe you.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "stress": "-S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Text them to ring the landline",
            "description": "You still have one. Nobody has rung it since 2011.",
            "critical_success": "The landline rings with a sound like a hundred forgotten Christmases. The call is warm and clear, and the cable is long enough for the sofa.",
            "success": "You find the phone under a pile of leaflets and the call goes through. It feels like being a character in a film.",
            "mild_success": "The landline works, but the only seat near it is a tiny stool for which you are far too tall.",
            "mild_failure": "The landline is answered by a recorded voice that sells conservatories. You listen to it all.",
            "failure": "The phone rings in the end, but you have forgotten how to answer one. The caller gives up.",
            "critical_failure": "You answer the landline and spend half an hour with a persistent salesman who knows your mother's name.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
        },
        {
            "label": "Go and stand in the garden",
            "description": "Signal, and a little rain.",
            "critical_success": "You step out into the evening, take the call under a sunset and decide this is how all calls should be.",
            "success": "The signal is strong by the shed. You take the call among the pots and enjoy the fresh air.",
            "mild_success": "You get a signal by the fence, as long as you stand very still. A bird judges you from a branch.",
            "mild_failure": "It starts to drizzle halfway through. You finish the call under a bin bag.",
            "failure": "You lock yourself out while pacing in circles. The call goes on while you try the windows.",
            "critical_failure": "You pace backwards into the pond. The call carries on, bubbles included.",
            "checks": {"health": 1, "fitness": 1},
            "effects": {"health": "+XS", "stress": "-S"},
            "critical_failure_sets": {"flags": ["mood_soggy"]},
        },
    ],
}
