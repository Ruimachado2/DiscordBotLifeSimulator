# Fixing car trouble when you choose to.

EVENT = {
    "id": "activity_garage",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "activity": True,
    "conditions": {
        "flags": [
            "item_car",
            "disaster_car",
        ],
    },
    "title": "The Garage",
    "description": "The car is not getting better on its own. Somebody with a spanner had better look.",
    "options": [
        {
            "label": "Book a full repair",
            "description": "Costly and thorough.",
            "critical_success": "Fixed, washed and vacuumed.",
            "success": "Fixed. It runs beautifully.",
            "mild_success": "Fixed, mostly, with a new small squeak.",
            "mild_failure": "The part is 'on order'. It's getting worse.",
            "failure": "They replace everything except the broken thing.",
            "critical_failure": "They find there's no part for this anywhere. The car is written off, and the bill still comes.",
            "effects": {
                "money": "-L",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "-disaster_car",
                ],
            },
            "failure_sets": {
                "flags": [
                    "spread_car",
                ],
            },
            "critical_failure_sets": {
                "flags": [
                    "-item_car",
                ],
            },
        },
        {
            "label": "Watch a video and do it yourself",
            "description": "Free. Probably.",
            "critical_success": "Fixed, and your own video gets more views than theirs.",
            "success": "Fixed. You feel very, very clever.",
            "mild_success": "It works, and you have one screw left over.",
            "mild_failure": "You only get as far as minute three of the video.",
            "failure": "You let something important leak out.",
            "critical_failure": "The video was for a boat.",
            "effects": {
                "intelligence": "+S",
            },
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "sets": {
                "flags": [
                    "-disaster_car",
                ],
            },
            "failure_sets": {
                "flags": [
                    "spread_car",
                ],
            },
        },
    ],
}
