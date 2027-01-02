# Say It Again

EVENT = {
    "id": "wed_renew_on_the_bandstand",
    "stages": ["adult", "senior"],
    "conditions": {
        "partner": "married",
    },
    "weight": 2,
    "once": True,
    "title": "Say It Again",
    "description": "The bandstand is free on Sunday. {partner} wonders aloud whether you'd marry them all over again.",
    "options": [
        {
            "label": "Throw a proper party",
            "key": "throw_a_proper_do",
            "description": "Vows, cake, a small brass band.",
            "critical_success": "The whole town turns out and the band refuses to stop. It beats the first one.",
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
            },
            "success": "A beautiful day, and {partner} looks so happy.",
            "mild_success": "A nice day, mostly dry.",
            "mild_failure": "The band only knows one tune.",
            "failure": "It pours, and half the chairs blow away.",
            "critical_failure": "The bandstand was double booked with a dog show, and the dogs were there first.",
            "effects": {
                "happiness": "+L",
                "social": "+M",
                "money": "-M",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Write new vows",
            "description": "Honest ones, this time.",
            "critical_success": "{partner} has them framed over the kettle.",
            "success": "They cry in the good way.",
            "mild_success": "They laugh at the bit about the toenails.",
            "mild_failure": "Yours are mostly about chores.",
            "failure": "You read the shopping list by mistake.",
            "critical_failure": "You promise to 'put up with' them, and have to explain for a week.",
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "conduct": "honest",
        },
        {
            "label": "Just the two of you",
            "description": "No audience.",
            "critical_success": "You say them on the bandstand at dawn. It's perfect.",
            "success": "Quiet and lovely.",
            "mild_success": "Lovely, apart from a jogger.",
            "mild_failure": "A cleaner asks you to move.",
            "failure": "You both forget what you meant to say.",
            "money_lost": {"critical_failure": -100},
            "critical_failure_effects": {"happiness": -20},
            "critical_failure": "You drop a ring between the boards, spend the day fishing for it, and end up buying another.",
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "difficulty": "easy",
        },
        {
            "label": "Say once was plenty",
            "description": "Affectionately.",
            "critical_success": "{partner} agrees with such relief that you both go for chips.",
            "success": "They laugh and kiss your nose.",
            "mild_success": "They shrug.",
            "mild_failure": "They go a bit quiet.",
            "failure": "You're on washing up for a month.",
            "critical_failure": "They ask what exactly you meant by 'plenty', and the afternoon is lost.",
            "effects": {
                "stress": "-S",
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
        },
    ],
}
