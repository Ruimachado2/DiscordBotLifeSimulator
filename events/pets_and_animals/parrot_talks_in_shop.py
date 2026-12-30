# The Snail Race

EVENT = {
    "id": "pet_tortoise_painting",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Snail Race",
    "description": "The pub is holding a snail race and you have been handed a snail with a number three on its shell. It looks at you, or possibly past you.",
    "options": [
        {
            "label": "Coach it with lettuce",
            "description": "Hold the leaf just ahead.",
            "critical_success": "A course record! The pot is yours, and the snail takes a long, modest bow.",
            "success": "It wins by a clear half an inch.",
            "mild_success": "It comes second.",
            "mild_failure": "It stops to eat the leaf you dropped.",
            "failure": "It goes backwards with total conviction.",
            "critical_failure": "It goes into its shell and the whole pub blames your coaching.",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Put a fiver on it",
            "description": "Faith.",
            "critical_success": "It storms home at forty to one.",
            "success": "It wins at short odds, and that's still money.",
            "mild_success": "It places, and you get your stake back.",
            "mild_failure": "It's beaten by a nose it hasn't got.",
            "failure": "It doesn't leave the line.",
            "critical_failure": "It's disqualified for climbing onto another snail, and you pay a forfeit.",
            "effects": {
                "money": "-XS",
                "happiness": "+M",
            },
            "failure_effects": {
                "happiness": "-S",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+XL",
                "success": "+M",
                "mild_success": "+XS",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "difficulty": "hard",
        },
        {
            "label": "Set it free",
            "description": "Out of the back door.",
            "critical_success": "By morning your vegetables are untouched and every other garden has suffered. You're under its protection.",
            "success": "It glides off into the night, content.",
            "mild_success": "It goes as far as the step.",
            "mild_failure": "The landlord notices.",
            "failure": "You step on somebody else's champion on the way out.",
            "critical_failure": "It comes home with you, bringing several hundred friends.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "conduct": "kind",
        },
        {
            "label": "Commentate",
            "description": "Give it everything.",
            "critical_success": "Your call is so thrilling that the pub passes a hat round for you and books you again.",
            "success": "Gripping stuff. People are on their chairs.",
            "mild_success": "A solid commentary with one long silence.",
            "mild_failure": "You run out of things to say in the first inch.",
            "failure": "You call the wrong snail the winner and there's uproar.",
            "critical_failure": "You wave your arms and sweep the entire field off the table.",
            "effects": {
                "social": "+L",
            },
            "failure_effects": {
                "social": "-M",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
        },
    ],
}
