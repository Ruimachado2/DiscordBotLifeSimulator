# The Kettle's Lullaby

EVENT = {
    "id": "super_kettle_lullaby",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Kettle's Lullaby",
    "description": (
        "At 3 a.m. your kettle begins to boil all by itself, softly, and "
        "the whistle turns into a slow, gentle lullaby. It is almost "
        "beautiful. It's also switched off at the wall.\n\n"
        "The lullaby is aimed, quite clearly, at you."
    ),
    "options": [
        {
            "label": "Let it sing you to sleep",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["pet_toaster"],
                    },
                    "success": "The toaster must have had a word. The kettle sings its very best and you have the finest night's sleep in months.",
                    "failure": "The toaster joins in, out of time, with a loud ping on every chorus. You wake with a headache.",
                },
            ],
            "description": "It's a very good tune.",
            "critical_success": "You sleep for ten blissful hours and wake full of energy. The kettle hums happily and makes your tea in the morning, perfectly.",
            "success": "You drift off in minutes and have the best night's sleep you've had in months.",
            "mild_success": "You sleep rather well, though your dreams are full of very small, polite steam.",
            "mild_failure": "There's something not quite right about the lullaby. You sleep, but wake in the night humming a tune you don't know.",
            "failure": "The song gets stuck in your head and you wake up tired, with a headache and a faint whistling in your left ear.",
            "critical_failure": "You sleep right through your alarm, the lullaby following you into the next day. You walk around humming and nobody can tell you why.",
            "checks": {"health": 1, "happiness": 1},
            "effects": {"stress": "-M", "health": "+S"},
            "critical_failure_effects": {"stress": 25},
        },
        {
            "label": "Make a cup of tea",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["toaster_grudge"],
                    },
                    "failure": "The tea tastes of burnt crumbs. The kettle has been talking to the toaster.",
                    "critical_failure": "The kettle pours the tea beside the cup, on purpose. From the worktop, the toaster clicks approvingly.",
                },
            ],
            "description": "It was boiling anyway.",
            "critical_success": "The kettle pours itself, brews for exactly four minutes and the tea is the best you have ever had. You sit up and sip in glorious, quiet joy.",
            "success": "The tea is hot, strong and gently soothing. You go back to bed feeling pampered.",
            "mild_success": "The tea is fine, although it tastes slightly of lullaby. It's not unpleasant.",
            "mild_failure": "The kettle goes silent as you pour, like it was offended. The tea is lukewarm.",
            "failure": "The tea tastes strongly of cold midnight. You drink it anyway and feel faintly watched.",
            "critical_failure": "The kettle whistles in a rage and boils over. You mop the kitchen at 3 a.m. and the lullaby turns into a sulk.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
        },
        {
            "label": "Hum along",
            "description": "Duet with the kettle.",
            "critical_success": "You harmonise so beautifully that the kettle bursts into a tiny steam applause. You've never felt so talented and you're not even sure why.",
            "success": "You and the kettle make a good pair. You hum until dawn and feel oddly refreshed.",
            "mild_success": "You hit most of the notes and the kettle forgives the rest. It's a nice, strange time.",
            "mild_failure": "You are a bit flat and the kettle goes silent in a stiff way. You feel embarrassed in front of a household appliance.",
            "failure": "The kettle changes key mid-song and you cannot follow. You end up shouting off-key at it.",
            "critical_failure": "You sing so badly the kettle switches off with a deafening click and a neighbour bangs on the wall. The lullaby does not return.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Unplug it. Properly, from the wall",
            "description": "Just to be sure.",
            "critical_success": "The kettle goes silent and is never strange again. As a bonus, the plug turns out to have been loose and your electricity bill drops.",
            "success": "You pull the plug and the song stops. You sleep deeply, and slightly smugly.",
            "mild_success": "You unplug it and it goes quiet, apart from one last, faint, rather rude hiss.",
            "mild_failure": "It's already unplugged. You stand in the dark kitchen holding the plug and feeling silly.",
            "failure": "You unplug the wrong thing and the fridge goes quiet instead. You lose a lot of food by morning.",
            "critical_failure": "The kettle plugs itself back in with a click and sings louder. You give up and stand in the garden until sunrise.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "money": "-S"},
            "critical_failure_effects": {"stress": 30, "health": -15},
        },
    ],
}
