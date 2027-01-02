# Take a Courgette

EVENT = {
    "id": "date_courgette_glut",
    "stages": ["adult", "senior"],
    "conditions": {
        "partner": "single",
    },
    "weight": 2,
    "title": "Take a Courgette",
    "description": "A stranger on the allotment path is giving away courgettes and looks desperate. They have forty. You have two hands.",
    "options": [
        {
            "label": "Take the lot",
            "description": "Heroic.",
            "critical_success": "They're so grateful that they cook with you all summer, and you're still together when the frost comes.",
            "success": "They help you carry them home and stay for soup. You're a couple.",
            "mild_success": "Somewhere around the fifth courgette fritter you become a couple.",
            "mild_failure": "You drop them all down the path.",
            "failure": "You can't get through your own door.",
            "critical_failure": "You're found under a heap of them, and they go for help and don't come back.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "conduct": "kind",
            "effects": {
                "happiness": "+M",
                "fitness": "+S",
            },
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Offer a recipe",
            "description": "Courgette cake.",
            "critical_success": "The cake is a triumph. They declare you a genius and will not let you go.",
            "success": "They come round to taste it. It becomes a weekly thing, and more.",
            "mild_success": "It's a bit damp, but they're charmed and you're seeing each other.",
            "mild_failure": "You forget the eggs.",
            "failure": "They've heard it, and it's their own recipe.",
            "critical_failure": "The cake explodes and they take their courgettes elsewhere.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "social": "+M",
                "happiness": "+M",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Take one and nod",
            "description": "Sensible.",
            "critical_success": "It's the best courgette of your life.",
            "success": "A nice supper.",
            "mild_success": "A fair supper.",
            "mild_failure": "It's mostly water.",
            "failure": "It's gone soft.",
            "critical_failure": "They give you another nine while you're not looking.",
            "effects": {
                "health": "+S",
                "stress": "-XS",
            },
            "difficulty": "easy",
        },
        {
            "label": "Hide behind the water barrel",
            "key": "hide_behind_the_water_butt",
            "description": "No more vegetables.",
            "critical_success": "A perfect hiding place, and a lovely nap.",
            "success": "You escape courgette free.",
            "mild_success": "You escape with two.",
            "mild_failure": "Your hat gives you away.",
            "failure": "You fall into the water barrel.",
            "critical_failure": "They find you, soaking wet, and leave the whole wheelbarrow on your doorstep.",
            "effects": {
                "stress": "-S",
            },
            "checks": {
                "stress": -1,
            },
            "conduct": "shifty",
        },
    ],
}
