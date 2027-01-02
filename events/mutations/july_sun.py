# Photosynthesis in high summer.

EVENT = {
    "id": "mut_july_sun",
    "title": "A Very Good July",
    "description": "The sun has been out for nine days. You've grown two new leaves and a disgraceful sense of wellbeing.",
    "season": "summer",
    "weight": 3,
    "conditions": {
        "flags": ["mut_photosynthesis"],
    },
    "options": [
        {
            "label": "Lie on the lawn all day",
            "description": "It's technically lunch.",
            "critical_failure": "You grow roots and have to be dug up.",
            "failure": "A neighbour mows round you, badly.",
            "mild_failure": "A bird nests on you.",
            "mild_success": "A full, green afternoon.",
            "success": "You're growing and glowing with health.",
            "critical_success": "You flower. People come from miles to see.",
            "checks": {
                "health": 1,
            },
            "effects": {
                "health": "+L",
                "happiness": "+M",
            },
            "failure_effects": {
                "health": -15,
                "stress": "+S",
            },
        },
        {
            "label": "Put the energy to use",
            "description": "You've got plenty.",
            "critical_failure": "You cut bits off yourself by accident.",
            "failure": "You overdo it and go limp.",
            "mild_failure": "You water the garden and then yourself.",
            "mild_success": "The shed gets painted.",
            "success": "A whole summer's jobs in a day.",
            "critical_success": "You do your jobs and the whole street's, humming.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
