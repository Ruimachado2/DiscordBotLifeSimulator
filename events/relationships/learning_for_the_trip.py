# The Map on the Wall

EVENT = {
    "id": "rel_road_trip_dream",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "experiences": ["-driving"],
        "partner": ["dating", "married"],
    },
    "weight": 4,
    "title": "The Map on the Wall",
    "description": "{partner} has pinned up a map with a wiggly red line. 'All the way round the coast,' they say. 'One of us just needs to drive.'",
    "options": [
        {
            "label": "Make it you",
            "description": "Start this week.",
            "critical_success": "You pass first go, and you set off with the windows down and singing.",
            "success": "You pass, and the red line gets its first tick.",
            "mild_success": "You pass, just in time for the drizzly season.",
            "mild_failure": "Failed. The map waits.",
            "failure": "Failed, and the instructor has moved away.",
            "critical_failure": "You drive the practice car into the sea wall, which was on the map.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "happiness": "+L",
                "intelligence": "+S",
                "money": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Both learn, as a race",
            "description": "Loser buys chips.",
            "critical_success": "You pass on the same morning and argue joyfully over who drives first.",
            "success": "You pass first and get your chips.",
            "mild_success": "You pass second, but you pass.",
            "mild_failure": "{partner} passes and you don't.",
            "failure": "Neither of you passes, and there are words.",
            "critical_failure": "You both fail and are each convinced it was the other's fault.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "happiness": "+L",
                "social": "+M",
            },
            "checks": {
                "happiness": 1,
            },
            "difficulty": "hard",
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Walk the coast instead",
            "description": "Boots, not wheels.",
            "critical_success": "You walk the whole line and feel unstoppable.",
            "success": "A glorious fortnight of walking.",
            "mild_success": "You manage half.",
            "mild_failure": "Blisters by lunch.",
            "failure": "You go the wrong way round.",
            "critical_failure": "You're cut off by the tide and rescued by a pedalo.",
            "effects": {
                "fitness": "+L",
                "happiness": "+M",
            },
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
            "failure_effects": {
                "health": "-S",
            },
        },
        {
            "label": "Take the map down",
            "description": "Be realistic.",
            "critical_success": "{partner} admits the line was mostly for decoration and you plan a lovely day out instead.",
            "success": "They agree it can wait.",
            "mild_success": "They agree, sadly.",
            "mild_failure": "They leave the pin in.",
            "failure": "They're hurt.",
            "critical_failure": "They put the map up again, in the loo, pointedly.",
            "effects": {
                "stress": "-S",
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "conduct": "honest",
        },
    ],
}
