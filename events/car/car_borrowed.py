# A teenager and your car.

EVENT = {
    "id": "car_borrowed",
    "stages": [
        "adult",
    ],
    "min_age": 38,
    "max_age": 58,
    "conditions": {
        "flags": [
            "item_car",
        ],
        "children": {
            "min": 1,
        },
        "not_happened": [
            {
                "event": "rel_baby_question",
                "option": "let_s_have_a_baby",
                "outcome": "win",
                "within_days": 84,
            },
            {
                "event": "rel_surprise_twins",
                "within_days": 84,
            },
        ],
    },
    "title": "Who's Had the Car?",
    "description": "The car is parked at an angle nobody sober could invent. The seat is pushed right back. {child} says they have never heard of cars.",
    "options": [
        {
            "label": "Have a calm word",
            "description": "Breathe first.",
            "critical_success": "They confess, apologise and wash it. You check for a fever.",
            "success": "An honest talk. They even refill the tank.",
            "mild_success": "A grudging sorry, and a promise to ask next time.",
            "mild_failure": "They admit to 'sort of' borrowing it and nothing else.",
            "failure": "You're told you're 'so dramatic' and the door slams.",
            "critical_failure": "The calm lasts four seconds. Nobody speaks until the weekend.",
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Hide the keys",
            "description": "In the freezer.",
            "critical_success": "So foolproof they buy a bus pass and thank you for the independence.",
            "success": "Foolproof. The car stays exactly where you left it.",
            "mild_success": "The car stays put, and so does the sulking.",
            "mild_failure": "They can't find the keys. Neither can you, until Sunday.",
            "failure": "They find them in under a minute. It's the first place they looked.",
            "critical_failure": "You forget where you hid them and pay for new ones.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Send them the bill",
            "description": "Petrol and one wing mirror.",
            "critical_success": "Paid in full with a tip. They've got a job and didn't say.",
            "success": "Paid in full. A lesson has been learned.",
            "mild_success": "They pay, slowly, with enormous sighs.",
            "mild_failure": "You get half, in small coins.",
            "failure": "They pay in promises.",
            "critical_failure": "They send back a bill for sixteen years of embarrassment. It's itemised, and you pay it.",
            "effects": {
                "happiness": "+S",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "money_gained": {
                "mild_failure": "+XS",
                "mild_success": "+S",
                "success": "+S",
                "critical_success": "+M",
            },
        },
    ],
}
