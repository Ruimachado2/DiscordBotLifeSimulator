# Doctor Sprocket wants to study a mutant.

EVENT = {
    "id": "cast_scientist_studies_you",
    "title": "For Science",
    "description": "{scientist} has arrived with a tape measure, a jar and a look of real joy. They're offering a small fee to study you.",
    "weight": 1,
    "conditions": {
        "cast": {
            "scientist": "met",
        },
        "mutations": {
            "min": 1,
        },
    },
    "options": [
        {
            "label": "Sit still for science",
            "description": "How bad can it be?",
            "critical_failure": "They press the wrong button and you grow something else.",
            "failure": "You're left in a cupboard over lunch.",
            "mild_failure": "A great deal of prodding.",
            "mild_success": "Some measurements and a biscuit.",
            "success": "They learn something wonderful and pay extra.",
            "critical_success": "They name a whole branch of science after you.",
            "checks": {
                "health": 1,
            },
            "critical_failure_sets": {
                "flags": ["mut_random"],
            },
            "sets": {
                "cast": {
                    "scientist": "+1",
                },
            },
            "effects": {
                "money": "+M",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+M",
                "health": "-S",
            },
        },
        {
            "label": "Refuse to be a specimen",
            "description": "You're a person.",
            "critical_failure": "They take a sample anyway and run.",
            "failure": "They sulk on your doorstep for a day.",
            "mild_failure": "They ask again, through the window.",
            "mild_success": "They put the jar away.",
            "success": "They apologise and make you tea.",
            "critical_success": "They're so moved that they publish a paper on manners.",
            "checks": {
                "social": 1,
            },
            "failure_sets": {
                "cast": {
                    "scientist": "-1",
                },
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
