# The Self-Stirring Mug

EVENT = {
    "id": "invent_self_stirring_mug",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Self-Stirring Mug",
    "description": (
        "You've put a tiny motor and a whisk in a mug, and it stirs your tea by itself. It's "
        "a triumph, except that it also stirs the room: the whirr gets louder every minute.\n\n"
        "It is now going round at some speed. The tea has formed a small whirlpool. A teaspoon "
        "is going round in it, rather nervously."
    ),
    "options": [
        {
            "label": "Unplug it",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_mug_civilisation",
                            },
                        ],
                    },
                    "mild_success": "Calm returns. Something tiny in the mug cheers. They got everywhere.",
                    "failure": "The teaspoon sticks in the ceiling, and you swear a very small flag is flying from it.",
                },
            ],
            "description": "Safety first. Tea second.",
            "critical_success": "The whirlpool settles into the best cup of tea you've ever had. You write the settings down on a napkin.",
            "success": "Calm returns. The tea is strong, sweet and perfectly blended, and you feel rather clever.",
            "mild_success": "It stops. The tea is fine, if a little foamy, and you spill only a bit.",
            "mild_failure": "The whisk keeps spinning for a minute after you unplug it. You stand very still.",
            "failure": "The whisk throws the teaspoon, which sticks in the ceiling like a tiny dart.",
            "critical_failure": "The mug spins off its saucer and takes your biscuits with it. The tea goes everywhere, including the ceiling.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "easy",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"money": "-XS"},
        },
        {
            "label": "Pitch it to a cafe",
            "description": "'Every cup stirred by a machine.'",
            "critical_success": "A cafe chain orders a hundred. The manager cries a bit and says 'it's the future', with oat milk.",
            "success": "A local cafe orders twelve for a trial. They love them. Customers sit watching their tea whirl.",
            "mild_success": "The cafe buys two, mostly for the entertainment. It's a start.",
            "mild_failure": "The manager tries one and it sprays his shirt. He is polite about it, in the way of a man who is not.",
            "failure": "The cafe's regulars complain that the whirr is 'upsetting the dog'. You are asked to take it away.",
            "critical_failure": "The mug flings a scalding teaspoon at a health inspector. You are fined and banned from three cafes.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"social": "-S"},
            "critical_failure_effects": {"social": -25},
            "money_lost": {"critical_failure": -60},
        },
        {
            "label": "Make it slower",
            "description": "A gentle stir is all anyone needs.",
            "critical_success": "The slow stir is oddly hypnotic. You sit and watch your tea for an hour, and feel entirely at peace.",
            "success": "A soft, sleepy swirl. Everyone who sees it asks for one. It's nearly good enough to sell.",
            "mild_success": "Slower, yes, but now it stirs at the speed of a sloth. You do get used to it.",
            "mild_failure": "You turn the dial too far and the whisk stops. Your tea is not stirred, and you are not pleased.",
            "failure": "You turn the dial the wrong way and the whisk spins backwards. The tea untwists, somehow, and is cold.",
            "critical_failure": "The dial snaps off and the mug resumes at full speed. It does not stop until Thursday.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Drink the whirlpool anyway",
            "description": "It's a bit mad. It's tea. Down it goes.",
            "critical_success": "Perfectly mixed and just the right temperature. It's the best tea of your life, and you tell everyone.",
            "success": "A lovely, frothy cuppa and a rush of confidence. You do a little dance in the kitchen.",
            "mild_success": "It's quite good, though you get a bit of teaspoon in your teeth.",
            "mild_failure": "You get half of it in your mouth and half down your front. Your shirt is now beige.",
            "failure": "The tea whirls up your nose. You sneeze with the force of a small cannon.",
            "critical_failure": "You swallow the teaspoon. It is still stirring. The doctors say they have never seen anything like it, and then, shortly afterwards, neither do you.",
            "checks": {"health": 1, "happiness": 1},
            "effects": {"happiness": "+M", "health": "+XS"},
            "failure_effects": {"health": "-XS"},
            "deadly": "Swallowed a teaspoon at full speed",
        },
    ],
}
