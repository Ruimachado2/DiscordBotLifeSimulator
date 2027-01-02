# Room for Two Under Here

EVENT = {
    "id": "date_shared_umbrella",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "conditions": {
        "partner": "single",
    },
    "weight": 2,
    "title": "Room for Two Under Here",
    "description": "It's raining sideways. A soaking wet stranger is sheltering in the chemist's doorway, and you have the only umbrella on the street.",
    "options": [
        {
            "label": "Offer to walk them home",
            "description": "It's probably on your way.",
            "critical_success": "You walk past their house twice because neither of you wants to stop. By the third time you're a couple.",
            "success": "They live twenty minutes the wrong way and you don't care. You're seeing each other by the weekend.",
            "mild_success": "The umbrella blows inside out, and you laugh so much that they ask to see you again, and again.",
            "mild_failure": "They live next door to the chemist. It's a very short romance.",
            "failure": "The umbrella folds up on their head. They'd rather get wet.",
            "critical_failure": "The umbrella takes off with you still holding it, and they watch you go.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "conduct": "kind",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Give them the umbrella",
            "description": "A grand gesture.",
            "critical_success": "It comes back the next day, mended, with a tin of shortbread.",
            "success": "They thank you warmly. Getting soaked has never felt so good.",
            "mild_success": "They say they'll return it, and give you a damp handshake as a promise.",
            "mild_failure": "You get soaked and they get a taxi straight away.",
            "failure": "You catch a small cold and lose a perfectly good umbrella.",
            "critical_failure": "They hand it straight to their friend, who has been waiting in a car.",
            "conduct": "kind",
            "money_lost": {
                "failure": "-XS",
                "critical_failure": "-XS",
            },
            "effects": {
                "happiness": "+M",
            },
            "checks": {
                "happiness": 1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Ask to shelter and chat",
            "description": "The rain can do the work.",
            "critical_success": "It rains for three hours, which is exactly long enough to fall for somebody. You do, both of you.",
            "success": "You talk about soup until the sun comes out, then agree to make some together. You're a couple.",
            "mild_success": "It's mostly small talk about guttering, but somehow you end up as a couple.",
            "mild_failure": "The rain stops after one sentence.",
            "failure": "You talk about the warts on your feet. They run into the downpour.",
            "critical_failure": "The awning above you empties itself over them as you finish your first joke. They think you timed it.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+M",
            },
            "checks": {
                "stress": -1,
            },
        },
        {
            "label": "Walk on whistling",
            "description": "Every person for themselves.",
            "critical_success": "You find a fiver stuck to your shoe at the end of the street.",
            "money_gained": {
                "critical_success": 5,
            },
            "success": "You get home perfectly dry and proudly drink a cup of tea.",
            "mild_success": "You get home dry apart from one foot.",
            "mild_failure": "A bus goes through a puddle beside you.",
            "failure": "You walk into a lamp post while enjoying your own whistling.",
            "critical_failure": "The wind turns the umbrella inside out directly in front of them.",
            "effects": {
                "stress": "-XS",
                "health": "+XS",
            },
            "difficulty": "easy",
        },
    ],
}
