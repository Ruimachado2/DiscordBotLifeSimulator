# Caught in the Confetti

EVENT = {
    "id": "wed_confetti_collision",
    "stages": ["teen", "young_adult", "adult"],
    "conditions": {
        "partner": "single",
    },
    "weight": 3,
    "title": "Caught in the Confetti",
    "description": "You're only walking past the church when a confetti cannon goes off early. You and a passer-by are now stuck together, mostly by paper and drizzle.",
    "options": [
        {
            "label": "Pick each other clean",
            "description": "This may take a while.",
            "critical_success": "It takes all afternoon, and by the last bit of paper you're a couple.",
            "success": "You find confetti in each other's ears and agree to check again on Friday. You're seeing each other.",
            "mild_success": "You keep finding bits for weeks, and excuses to meet, until it's official.",
            "mild_failure": "They'd rather do it themselves.",
            "failure": "The drizzle glues it on and they rush home.",
            "critical_failure": "You pull out an actual eyebrow hair.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "checks": {
                "stress": -1,
            },
        },
        {
            "label": "Join the reception as a pair",
            "description": "Nobody will check.",
            "critical_success": "Everyone at the party loves you, and you leave holding hands, with a slice of cake each.",
            "success": "Nobody suspects, and you keep pretending to be a couple until you are one.",
            "mild_success": "You're found out at pudding but run off together giggling. That's how it starts.",
            "mild_failure": "You're found out at the door.",
            "failure": "The bride's aunt asks questions you can't answer.",
            "critical_failure": "You're made to give a speech and name the wrong couple. You leave separately.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+L",
            },
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
            "conduct": "shifty",
            "failure_effects": {
                "happiness": "-S",
                "stress": 15,
            },
        },
        {
            "label": "Sweep it up for the vicar",
            "description": "Good citizen.",
            "critical_success": "The churchyard has never looked so tidy, and there's a box of cake in it for you.",
            "success": "A tidy path and a warm thank you.",
            "mild_success": "You get most of it.",
            "mild_failure": "The wind returns it.",
            "failure": "The broom snaps.",
            "critical_failure": "You sweep it all into the wedding car.",
            "effects": {
                "happiness": "+S",
                "fitness": "+S",
            },
            "conduct": "kind",
            "checks": {
                "fitness": 1,
            },
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
            },
        },
        {
            "label": "Keep walking, sparkling",
            "description": "Enjoy it.",
            "critical_success": "People stop to admire you all day.",
            "success": "You feel festive.",
            "mild_success": "You itch a bit.",
            "mild_failure": "It's down your collar.",
            "failure": "It's in your sandwich.",
            "critical_failure": "A gull thinks you're its picnic.",
            "effects": {
                "happiness": "+M",
                "stress": "-XS",
            },
            "difficulty": "easy",
        },
    ],
}
