# The Driving Game

EVENT = {
    "id": "home_arcade_driving",
    "stages": ["teen", "young_adult"],
    "min_age": 17,
    "conditions": {
        "experiences": ["-driving"],
    },
    "weight": 3,
    "title": "The Driving Game",
    "description": "The arcade on the pier has a driving machine with a real wheel, real pedals and a high score held by somebody called DOREEN.",
    "options": [
        {
            "label": "Practise until you're ready",
            "description": "Then book the real test.",
            "critical_success": "You beat the high score, take your real test the next day and pass easily.",
            "success": "The pedals teach you well. You pass your test a few weeks later.",
            "mild_success": "You pass the real test, though you keep looking for the coin slot.",
            "mild_failure": "You're superb on the machine and hopeless in a car.",
            "failure": "You pick up terrible habits and fail at once.",
            "critical_failure": "On your real test you try to drive over a ramp and collect a gem.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
                "money": "-XS",
            },
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
        },
        {
            "label": "Beat DOREEN",
            "description": "Her reign ends today.",
            "critical_success": "The score is yours and a crowd carries you to the candyfloss.",
            "success": "A new name at the top.",
            "mild_success": "Second place.",
            "mild_failure": "Not even close.",
            "failure": "You come last, behind a child who can't reach the pedals.",
            "critical_failure": "The machine prints DOREEN LAUGHS.",
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Ask a friendly regular to teach you",
            "description": "They know every gear.",
            "critical_success": "They turn out to be an instructor on their day off. You pass in a month.",
            "success": "They coach you right through to your real licence.",
            "mild_success": "You get your licence, and they still shout 'brake' when they see you.",
            "mild_failure": "They only teach the machine.",
            "failure": "They take your coins.",
            "critical_failure": "They report you to the arcade for shaking the wheel.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Play the coin pusher",
            "key": "play_the_penny_falls",
            "description": "Less to lose.",
            "critical_success": "An avalanche of pennies and a plastic crown.",
            "success": "You come out ahead.",
            "mild_success": "You win a keyring.",
            "mild_failure": "You win nothing.",
            "money_lost": {
                "critical_failure": "-XS",
            },
            "failure": "You lose your bus fare.",
            "critical_failure": "You lose your bus fare and walk home in a gale.",
            "effects": {
                "happiness": "+S",
                "money": "+XS",
            },
            "checks": {
                "happiness": 1,
            },
            "difficulty": "easy",
        },
    ],
}
