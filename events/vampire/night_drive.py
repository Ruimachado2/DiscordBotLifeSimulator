# A vampire with a car.

EVENT = {
    "id": "vampire_night_drive",
    "title": "Night Drive",
    "description": "The roads are empty, the moon is up and your coffin just fits in the boot if you leave it open.",
    "forms": ["vampire"],
    "weight": 3,
    "conditions": {
        "flags": ["item_car"],
        "experiences": ["driving"],
    },
    "options": [
        {
            "label": "Drive till nearly dawn",
            "description": "See how far you get.",
            "critical_failure": "Dawn catches you on the motorway. You finish the journey in the boot, smoking.",
            "critical_failure_effects": {"health": -30},
            "failure": "A flat tyre at half past five.",
            "mild_failure": "You get lost and hurry home.",
            "mild_success": "A pleasant loop of the ring road.",
            "success": "The sea at three in the morning, all yours.",
            "critical_success": "The best night since you gave up mornings. You're home with a minute to spare.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+L",
                "stress": "-M",
            },
            "failure_effects": {
                "health": "-M",
                "stress": "+M",
            },
        },
        {
            "label": "Offer late-night lifts",
            "key": "offer_lifts_to_night_owls",
            "description": "Cash, no biting.",
            "critical_failure": "You bite. It's in all the reviews.",
            "failure": "Your passenger notices the empty mirror.",
            "mild_failure": "One fare, who pays in buttons.",
            "mild_success": "A tidy night's takings.",
            "success": "Charming service and generous tips.",
            "critical_success": "A queue forms at midnight for your car.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "money": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "social": "-M",
            },
        },
    ],
}
