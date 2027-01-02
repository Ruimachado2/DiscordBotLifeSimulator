EVENT = {
    "id": "lintwold_static_storm",
    "title": "The Great Static Storm",
    "place": "lintwold",
    "description": (
        "The lint stops falling. Then it starts falling upwards. Your hair "
        "rises off your head, and blue sparks crackle along every fluffy "
        "hill. A Great Static Storm is coming, the kind that happens when "
        "a whole world rubs its socks on a carpet."
    ),
    "options": [
        {
            "label": "Shelter in a giant coat pocket",
            "description": "Pockets are the safest place in Lintwold.",
            "critical_success": "The pocket is huge, warm and full of forgotten sweets. You sit out the storm eating toffees. Best day in Lintwold.",
            "success": "You curl up in a vast tweed pocket and listen to the storm crackle past. Cosy and safe.",
            "mild_success": "The pocket has a hole in it, but you stay mostly dry and only slightly charged.",
            "mild_failure": "The pocket already has someone in it: a grumpy family of moths. They share, but they complain loudly.",
            "failure": "The coat the pocket belongs to gets up and walks off in the storm, with you in it. You're tossed about for hours.",
            "critical_failure": "The pocket is full of old tissues. You spend the storm wedged in them. You'll never be clean again.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Ride the lightning",
            "description": "Grab a spark and see where it goes.",
            "critical_success": "You ride a bolt of static across the whole sky, shouting for joy, and land on a hill with a view of all Lintwold. Your hair stays wild and grand for days.",
            "success": "You surf a crackling spark across three valleys and land laughing. Your hair is enormous now.",
            "mild_success": "You ride a small spark a short way. It's thrilling, and only burns your eyebrows a little.",
            "mild_failure": "The spark drops you after a few seconds into a lint drift. You're fine, but you buzz when you talk.",
            "failure": "The static throws you against a hanger tree. You're bruised, your hair won't lie down, and you smell of toast.",
            "critical_failure": "The bolt of static hits you full on. You're blasted across a valley, smoking, and wake up a long time later.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+L", "fitness": "+S"},
            "failure_effects": {"health": -25},
            "difficulty": "hard",
            "deadly": "Struck by static in Lintwold. Found years later in a wardrobe, very fluffy.",
        },
        {
            "label": "Bottle some of the static",
            "description": "There must be a use for this much electricity.",
            "critical_success": "You fill a jar with pure static and invent a way to power a torch with it. The moths call you a genius.",
            "success": "You catch a jarful of crackling blue static. It glows nicely at night and keeps the moths away. Some of it gets into your hair as well.",
            "mild_success": "You catch some static. It escapes by morning, but you learnt a lot.",
            "mild_failure": "The jar fills, then pops, then sticks to your face. It takes an hour to peel off.",
            "failure": "You rub the jar on your jumper to charge it and give yourself a terrible shock.",
            "critical_failure": "The jar explodes with a bang heard across Lintwold. You're dazed, a bit burnt and very unpopular with the moths.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15},
            "sets": {"flags": ["mood_electrified"]},
        },
        {
            "label": "Run to the hermit's hut",
            "description": "You remember where the cocoa was.",
            "conditions": {
                "happened": [
                    {
                        "event": "lintwold_hanger_woods",
                        "option": "follow_the_humming",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "The hermit has the kettle on already. She teaches you the storm song and sends you off with a flask that never gets cold.",
            "success": "You sit out the storm over cocoa, hearing the next chapter of the story about the world before the coats.",
            "mild_success": "The hut is full. You get half a mug and a corner.",
            "mild_failure": "The hut has moved. Huts do, here.",
            "failure": "You find the hut, but the storm finds you first.",
            "critical_failure": "The humming you follow this time is not the hermit.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "checks": {"intelligence": 1},
            "failure_effects": {"health": -20, "stress": "+S"},
        },
    ],
}
