# A frog with a hot tub doesn't need the pond.

EVENT = {
    "id": "frog_hot_tub",
    "title": "A Better Pond",
    "description": "From your lily pad you can see it: your own hot tub, warm, bubbling and enormous. Why are you living in a pond?",
    "forms": ["frog"],
    "weight": 3,
    "conditions": {
        "flags": ["item_hot_tub"],
    },
    "options": [
        {
            "label": "Move in",
            "description": "Luxury amphibian living.",
            "critical_failure": "The lid closes and somebody switches on the heat. It is a long, hot, dark day, and you don't see the end of it. Frogs should read the dial.",
            "failure": "The bubbles fire you over the fence.",
            "mild_failure": "It's far too warm. You climb out, a little bit cooked.",
            "mild_success": "A pleasant soak before the chlorine gets to you.",
            "success": "The finest day of your frog life.",
            "critical_success": "Other frogs hear of it. You're their king by teatime.",
            "checks": {
                "health": 1,
            },
            "effects": {
                "happiness": "+L",
                "stress": "-L",
            },
            "failure_effects": {
                "health": "-M",
            },
            "deadly": "Gently poached in a hot tub",
        },
        {
            "label": "Stay in the pond like a sensible frog",
            "description": "Cold water builds character.",
            "critical_failure": "A heron notices you being sensible.",
            "failure": "You sulk so hard you miss a fly.",
            "mild_failure": "You stare at the bubbles all day.",
            "mild_success": "A quiet day.",
            "success": "The pond is lovely and you know it.",
            "critical_success": "A damselfly lands on your nose. No tub could offer that.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
