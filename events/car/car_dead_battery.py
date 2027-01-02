# A flat battery: annoying, not lasting.

EVENT = {
    "id": "car_dead_battery",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "flags": [
            "item_car",
        ],
    },
    "title": "Click",
    "description": "You're late for something. You turn the key. The car says 'click', and then, after some thought, 'click'.",
    "options": [
        {
            "label": "Ask a neighbour for a jump start",
            "description": "Somebody has the cables.",
            "critical_success": "Your neighbour starts it, then gives you the cables to keep.",
            "success": "A quick jump and you're away, only a bit late.",
            "mild_success": "It starts, after a long talk about their hip.",
            "mild_failure": "The cables are the neighbour's, the advice is endless and the car stays dead.",
            "failure": "No neighbour answers, though several curtains move.",
            "critical_failure": "You connect them backwards. Both cars go dark, and the neighbour goes very quiet.",
            "effects": {
                "social": "+S",
            },
            "checks": {
                "social": 1,
            },
            "standing": {
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
        },
        {
            "label": "Push it until it starts",
            "key": "push_it_and_bump_start_it",
            "description": "The hill will do the work.",
            "critical_success": "It roars into life and you leap in like someone in a film.",
            "success": "You push, it starts first time. A passer-by claps.",
            "mild_success": "It starts on the third try. Your back is not happy.",
            "mild_failure": "It starts, briefly, and stops at the lights.",
            "failure": "You push it to the bottom of the hill. It's still dead, and now it's at the bottom of a hill.",
            "critical_failure": "It rolls off, swings round at the bottom of the hill and comes back for you. It starts first time.",
            "effects": {
                "fitness": "+S",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
            "checks": {
                "fitness": 1,
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "deadly": "Run over by their own car while bump starting it",
        },
        {
            "label": "Buy a new battery",
            "description": "Solve it properly.",
            "critical_success": "The shop fits it for free because you said please.",
            "success": "The car starts first time and sounds pleased about it.",
            "mild_success": "Fitted, at last, with only one skinned knuckle.",
            "mild_failure": "It takes all day to fit and you miss the thing entirely.",
            "failure": "The new battery is as flat as the old one.",
            "critical_failure": "You buy the wrong size. There are no refunds. It now lives on the kitchen table.",
            "effects": {
                "money": "-S",
                "stress": "-S",
            },
        },
    ],
}
