# The Borrowed Dog

EVENT = {
    "id": "pet_dog_borrowers",
    "title": "The Borrowed Dog",
    "description": "A neighbour has to go out for the day and has left you in charge of a large, hopeful dog called Mustard. The lead is already in your hand.",
    "options": [
        {
            "label": "Take him on a long walk",
            "description": "Over the headland.",
            "critical_success": "You both return glowing, and the neighbour pays you far too much.",
            "success": "A splendid walk. He behaves like a gentleman.",
            "mild_success": "He walks you rather than you walking him.",
            "mild_failure": "He finds something to roll in.",
            "failure": "He pulls you over in the mud.",
            "critical_failure": "He tows you into the duck pond in front of the bowls club.",
            "effects": {
                "fitness": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -20,
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
            },
            "standing": {
                "success": {
                    "neighbours": "+1",
                },
                "failure": {
                    "neighbours": "-1",
                },
            },
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Teach him to roll over",
            "description": "Show the neighbour a new trick.",
            "critical_success": "He learns six tricks and the neighbour weeps with pride.",
            "success": "He rolls over, with flair.",
            "mild_success": "He lies down, which is nearly it.",
            "mild_failure": "He teaches you to roll over.",
            "failure": "He chews the training treats, the bag and a cushion.",
            "critical_failure": "He learns to howl at the word 'no' and nothing else.",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_lost": {
                "failure": "-S",
            },
            "standing": {
                "critical_success": {
                    "neighbours": "+2",
                },
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Nap together on the sofa",
            "description": "Looking after a dog is a serious job.",
            "critical_success": "A perfect afternoon, and you find the neighbour has left a thank-you note with cash in it.",
            "success": "Warm, peaceful and snoring.",
            "mild_success": "He takes three quarters of the sofa.",
            "mild_failure": "He snores in your ear.",
            "failure": "He is sick on your socks.",
            "critical_failure": "You wake to find he has eaten the neighbour's house keys.",
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "standing": {
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
            "difficulty": "easy",
        },
        {
            "label": "Say you're allergic",
            "description": "A small fib.",
            "critical_success": "The neighbour believes you, apologises and brings round a pie.",
            "success": "The dog goes elsewhere and you have your day back.",
            "mild_success": "The neighbour looks doubtful but takes him.",
            "mild_failure": "The neighbour has tablets for that.",
            "failure": "You're spotted patting a dog ten minutes later.",
            "critical_failure": "The neighbour tells the whole street you're a fibber.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "standing": {
                "failure": {
                    "neighbours": "-1",
                },
                "critical_failure": {
                    "neighbours": "-2",
                },
            },
            "conduct": "shifty",
            "checks": {
                "social": 1,
            },
        },
    ],
}
