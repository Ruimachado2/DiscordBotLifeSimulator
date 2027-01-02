# Just Looking

EVENT = {
    "id": "wed_ring_window",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "partner": "dating",
    },
    "weight": 3,
    "title": "Just Looking",
    "description": "You and {partner} have stopped outside the jeweller's. Neither of you is moving. The jeweller has started unlocking the door hopefully.",
    "options": [
        {
            "label": "Go in together",
            "description": "Just to look.",
            "critical_success": "You come out with two rings that fit first time, and marry the following week.",
            "success": "You choose together, and the wedding follows soon after.",
            "mild_success": "You choose the cheapest tray and have a very happy, very small wedding.",
            "mild_failure": "Your finger swells and the ring is stuck. You buy it and postpone everything.",
            "failure": "You argue about gold in front of the jeweller.",
            "critical_failure": "{partner} faints at the price and you both go home.",
            "sets": {
                "partner": "married",
            },
            "effects": {
                "happiness": "+L",
                "money": "-M",
            },
            "checks": {
                "happiness": 1,
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Make one from a teaspoon",
            "description": "Romance and metalwork.",
            "critical_success": "It's so beautiful that they say yes at once and the jeweller asks for lessons.",
            "success": "They say yes, and you marry wearing cutlery.",
            "mild_success": "They say yes, though the ring still looks a lot like a spoon. You're married.",
            "mild_failure": "It comes out as a lump.",
            "failure": "You ruin the whole drawer of spoons.",
            "critical_failure": "It gets stuck on your own finger and the fire brigade come.",
            "sets": {
                "partner": "married",
            },
            "effects": {
                "happiness": "+L",
                "intelligence": "+S",
            },
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "stress": 15,
            },
        },
        {
            "label": "Steer them to the cake shop",
            "description": "Look in a different window.",
            "critical_success": "The buns are so good that both of you forget rings entirely, happily.",
            "success": "A sweet escape.",
            "mild_success": "They know what you did, but eat the bun.",
            "mild_failure": "They look back over their shoulder.",
            "failure": "They say 'we can talk, you know'.",
            "critical_failure": "The cake shop has a wedding cake in the window.",
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "conduct": "shifty",
        },
        {
            "label": "Say what you really think",
            "description": "About marriage.",
            "critical_success": "You find you agree completely, and feel closer than ever.",
            "success": "A good honest talk on the pavement.",
            "mild_success": "You agree to think about it.",
            "mild_failure": "It comes out wrong.",
            "failure": "They take it badly.",
            "critical_failure": "The jeweller joins in with his views and won't stop.",
            "effects": {
                "social": "+M",
                "stress": "-S",
            },
            "checks": {
                "social": 1,
            },
            "conduct": "honest",
        },
    ],
}
