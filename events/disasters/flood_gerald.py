# Gerald and a flood.

EVENT = {
    "id": "disaster_flood_gerald",
    "title": "A Very Small Boat",
    "description": "Round the corner of the hallway comes a soap dish with a lolly stick for a mast. Gerald is at the helm and they look serious.",
    "no_tokens": True,
    "weight": 3,
    "conditions": {
        "flags": ["disaster_flood"],
        "cast": {
            "hamster": {
                "min": 1,
            },
        },
    },
    "options": [
        {
            "label": "Follow their lead",
            "description": "They know the way.",
            "critical_failure": "Gerald sails into the drain and you have to fish them out.",
            "failure": "The mast falls off and they blame you.",
            "mild_failure": "A long voyage round the sofa.",
            "mild_success": "They show you which bit to plug.",
            "success": "Gerald finds the leak and you stop it together.",
            "critical_success": "A legendary voyage. The water runs away from them.",
            "checks": {
                "intelligence": 1,
            },
            "sets": {
                "flags": ["-disaster_flood"],
                "cast": {
                    "hamster": "+1",
                },
            },
            "failure_sets": {
                "flags": ["spread_flood"],
            },
            "effects": {
                "happiness": "+L",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Get them to safety",
            "description": "Captains first.",
            "critical_failure": "They bite you for mutiny.",
            "failure": "They refuse to leave the ship. The water rises.",
            "mild_failure": "You save the boat and lose the captain for an hour.",
            "mild_success": "You put them on a high shelf.",
            "success": "Safe, dry and grateful.",
            "critical_success": "They kiss your thumb. You'd do anything for them.",
            "checks": {
                "social": 1,
            },
            "sets": {
                "cast": {
                    "hamster": "+2",
                },
            },
            "failure_sets": {
                "flags": ["spread_flood"],
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
