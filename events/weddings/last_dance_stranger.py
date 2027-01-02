# The Last Dance

EVENT = {
    "id": "wed_last_dance_stranger",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "partner": "single",
    },
    "weight": 3,
    "title": "The Last Dance",
    "description": "The wedding disco is winding down. One other guest is still on the floor, holding their shoes and looking hopefully round the room.",
    "options": [
        {
            "label": "Offer a hand",
            "description": "The slow one is starting.",
            "critical_success": "The DJ plays it three more times just for you two. You leave as a couple, to applause from the caterers.",
            "success": "You sway until the lights come up and swap numbers. Soon you're a couple.",
            "mild_success": "You tread on each other equally, which they call fair, and you start seeing each other.",
            "mild_failure": "The slow song turns out to be about ducks.",
            "failure": "They were only waiting for a taxi.",
            "critical_failure": "You step on their bare toes and they're carried to the car.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Do your special dance move",
            "key": "do_your_signature_move",
            "description": "Nobody has ever seen anything like it.",
            "critical_success": "The move is magnificent. They join in, the whole marquee follows, and you go home together for good.",
            "success": "They're helpless with laughter and ask you out before you've stood up.",
            "mild_success": "It half works. They like the half that did, and you're dating.",
            "mild_failure": "Your trousers make a noise.",
            "failure": "You slide into the legs of the gift table.",
            "critical_failure": "You take down the fairy lights, the disco and very nearly the bride.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+L",
                "social": "+M",
            },
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
            "failure_effects": {
                "happiness": "-S",
                "health": "-XS",
            },
        },
        {
            "label": "Share the leftover cake",
            "description": "Sit this one out, deliciously.",
            "critical_success": "You share the top of the cake with two spoons and talk until breakfast. That's the start of the two of you.",
            "success": "There's one slice and you halve it perfectly. You're seeing each other within the week.",
            "mild_success": "It's mostly icing, but the company is good enough to become a habit.",
            "mild_failure": "The cake was being saved for somebody's gran.",
            "failure": "The slice hits the floor, icing down.",
            "critical_failure": "They turn out to be asleep, and have been for some minutes.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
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
            "label": "Call it a night",
            "description": "Your feet have had enough.",
            "critical_success": "You get a lift home in the vintage car, waving like royalty.",
            "success": "Bed, toast, bliss.",
            "mild_success": "You get home, though your ears ring until noon.",
            "mild_failure": "You leave your coat behind.",
            "failure": "You walk into the wrong marquee and are made to do a speech.",
            "critical_failure": "You miss the minibus and share a bench with a drummer who only talks about drums.",
            "effects": {
                "stress": "-S",
                "health": "+XS",
            },
            "difficulty": "easy",
        },
    ],
}
