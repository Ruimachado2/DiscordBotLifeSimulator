# Local Hero Interview

EVENT = {
    "id": "radio_interview",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Local Hero Interview",
    "description": "Puddle FM wants to interview a local hero. Theirs cancelled. You were walking past.",
    "conditions": {
        "cast": {
            "neighbour": "met",
        },
    },
    "options": [
        {
            "label": "Invent a heroic deed",
            "description": "Something with a canal.",
            "critical_success": "Your tale is so vivid that the council puts up a small plaque.",
            "success": "They lap it up. A free drink follows you about for weeks.",
            "mild_success": "They believe the start.",
            "mild_failure": "You contradict yourself about which canal.",
            "failure": "There's no canal here. The host knows this.",
            "critical_failure": "The person you claim to have rescued rings in, baffled and cross.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "social": "+L",
                "happiness": "+M",
            },
            "failure_effects": {
                "social": "-M",
            },
            "sets": {
                "rep": {
                    "council": "+1",
                },
            },
            "failure_sets": {
                "flags": ["mood_humiliated"],
            },
        },
        {
            "label": "Be honest and modest",
            "description": "You once returned a trolley.",
            "critical_success": "The trolley story moves the nation, or at least the postcode. A shop sends a hamper.",
            "success": "A charming little chat. You go down well.",
            "mild_success": "Pleasant and very short.",
            "mild_failure": "The host falls asleep.",
            "failure": "It turns out it was someone's own trolley.",
            "critical_failure": "The trolley's true returner is listening.",
            "effects": {
                "social": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Praise {neighbour} instead",
            "description": "Mr Pemberton is listening.",
            "critical_success": "{neighbour} is so touched that he presents you with a marrow and his full approval.",
            "success": "{neighbour} glows. You're in his good books for ages.",
            "mild_success": "He's pleased, but corrects several details.",
            "mild_failure": "He thinks you're being sarcastic.",
            "failure": "You praise him for his neighbour's lawn.",
            "critical_failure": "You mention the ceremonial hat. You were never to mention the hat.",
            "effects": {
                "social": "+M",
            },
            "sets": {
                "cast": {
                    "neighbour": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "neighbour": "-1",
                },
            },
        },
    ],
}
