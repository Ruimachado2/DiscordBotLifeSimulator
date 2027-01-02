# A rock star writes through it.

EVENT = {
    "id": "depression_sad_album",
    "title": "The Sad Album",
    "description": "You've been looking at your guitar all week. You have songs inside you, and none of them are cheerful.",
    "weight": 2,
    "conditions": {
        "flags": ["depressed", "signed_rockstar"],
    },
    "options": [
        {
            "label": "Write it all down",
            "description": "All the sad parts.",
            "critical_failure": "You write one line and hate it for a week.",
            "failure": "Nothing comes.",
            "mild_failure": "You write a few sad verses and put them in a drawer.",
            "mild_success": "Writing it helps more than you expected.",
            "success": "You make an honest record and feel much lighter.",
            "critical_success": "It's your best work. Thousands write to say they felt it too.",
            "difficulty": "easy",
            "checks": {
                "intelligence": 1,
            },
            "sets": {
                "gloom": "-4",
            },
            "effects": {
                "happiness": "+M",
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Play something silly",
            "key": "play_something_daft",
            "description": "A song about a turnip.",
            "critical_failure": "The turnip song makes you cry.",
            "failure": "You can't find a rhyme for turnip.",
            "mild_failure": "You almost smile.",
            "mild_success": "You catch yourself humming.",
            "success": "You laugh for the first time in a while.",
            "critical_success": "The turnip song is a surprise hit, and you feel like yourself.",
            "checks": {
                "happiness": 1,
            },
            "sets": {
                "gloom": "-2",
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "happiness": "-XS",
            },
        },
    ],
}
