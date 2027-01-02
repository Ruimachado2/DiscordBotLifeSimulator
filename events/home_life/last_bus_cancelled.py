# The Number Nine Is No More

EVENT = {
    "id": "home_bus_cancelled",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "experiences": ["-driving"],
        "age": {
            "min": 21,
        },
    },
    "weight": 4,
    "title": "The Number Nine Is No More",
    "description": "A notice on the bus shelter says the number nine has been 'rested', which means stopped. It was your only bus.",
    "options": [
        {
            "label": "Learn to drive at last",
            "description": "Be your own bus.",
            "critical_success": "You pass first time and give half the bus queue a lift. They cheer.",
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
            },
            "success": "You pass, and never wait in the rain again.",
            "mild_success": "You pass on a second go.",
            "mild_failure": "A turn in the road should take three moves. Yours takes nine, and you fail.",
            "failure": "You fail, and walk home.",
            "critical_failure": "You stall across the bus lane that no longer has a bus.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "happiness": "+M",
                "stress": "+S",
                "money": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Campaign for the bus",
            "description": "Protest signs, early in the morning.",
            "critical_success": "The number nine returns with your name on the front, to the council's great annoyance.",
            "success": "The bus comes back on alternate days.",
            "mild_success": "A minibus appears on Fridays.",
            "mild_failure": "The council writes back with a leaflet.",
            "failure": "Your petition blows away.",
            "critical_failure": "They rest the number ten as well.",
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "standing": {
                "critical_success": {
                    "council": "-1",
                    "neighbours": "+2",
                },
                "success": {
                    "neighbours": "+1",
                },
            },
        },
        {
            "label": "Walk everywhere",
            "description": "Legs are free.",
            "critical_success": "You're the fittest you've been in years, and you know every cat.",
            "success": "Brisk and healthy.",
            "mild_success": "Tiring but fine.",
            "mild_failure": "Your feet complain.",
            "failure": "You're soaked daily.",
            "critical_failure": "You take a short cut through a field with a bull.",
            "effects": {
                "fitness": "+L",
                "stress": "+XS",
            },
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Ride your bike",
            "description": "Mind the hill.",
            "critical_success": "You roll downhill to town, singing.",
            "success": "A very pleasant ride.",
            "mild_success": "You push it up the hill.",
            "mild_failure": "A flat tyre.",
            "failure": "You meet a pothole.",
            "critical_failure": "You meet an even bigger pothole.",
            "effects": {
                "fitness": "+M",
                "happiness": "+M",
            },
            "checks": {
                "health": 1,
            },
            "failure_effects": {
                "health": -15,
            },
        },
    ],
}
