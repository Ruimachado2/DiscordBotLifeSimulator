# Life as Chief of the Street, drawn now and then. A natural 1 on most
# options loses the sash, and it can be handed back.

EVENT = {
    "id": "battle_member_duties",
    "title": "Chief's Business",
    "description": "There's a queue at your gate. One has a complaint about a wind chime, one has a parcel dispute and one just likes the queue. A Chief's work is never done, and most of it is about bins.",
    "faction": "neighbours",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "flags": [
            "member_neighbours",
        ],
        "form": "human",
    },
    "weight": 3,
    "options": [
        {
            "label": "Hear them all out",
            "description": "One at a time, with tea.",
            "critical_success": "Your ruling on the parcel is so wise that somebody writes it on the postbox.",
            "success": "You settle the lot by teatime. They're saying you were made for this.",
            "mild_success": "Everyone leaves fairly satisfied, apart from the queue enthusiast, who rejoins.",
            "mild_failure": "You solve one and start another.",
            "failure": "You nod off during the wind chime.",
            "critical_failure": "You side with both of them, in writing. The street holds a vote and takes back the sash.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+L",
                "stress": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "critical_failure_sets": {
                "flags": [
                    "-member_neighbours",
                ],
            },
        },
        {
            "label": "Inspect the bins",
            "description": "Sash on. Torch out.",
            "critical_success": "Somebody's left you a plate of biscuits on top of a bin, with a ribbon.",
            "success": "Not a lid out of place. You feel enormous pride.",
            "mild_success": "All in order, more or less.",
            "mild_failure": "You find one yoghurt pot unrinsed and lose the argument about it.",
            "failure": "You tell off a bin that turns out to be yours.",
            "critical_failure": "You're found head first in the vicar's recycling at midnight. The sash is taken back by a show of hands.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "critical_failure_sets": {
                "flags": [
                    "-member_neighbours",
                ],
            },
        },
        {
            "label": "Let your deputy handle it",
            "description": "Mr Pemberton's been waiting by the gate anyway.",
            "critical_success": "He brings you a written report with a little drawing of you in the sash.",
            "success": "He sorts the lot and lets you think you helped.",
            "mild_success": "He sorts most of it. You get an afternoon off.",
            "mild_failure": "He sends them all back with a form.",
            "failure": "He makes it worse and says it was your idea.",
            "critical_failure": "He handles it so well that they give him your sash.",
            "checks": {
                "stress": -1,
            },
            "difficulty": "easy",
            "effects": {
                "stress": "-L",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "critical_failure_sets": {
                "flags": [
                    "-member_neighbours",
                ],
            },
        },
        {
            "label": "Hand back the sash",
            "description": "Somebody else can have the wind chimes.",
            "critical_success": "They give you a round of applause and the sash to keep as a tea towel. You're free.",
            "success": "A very nice little send-off. You're an ordinary neighbour again.",
            "mild_success": "You hand it back. There's polite applause.",
            "mild_failure": "They don't notice for some time. You're free all the same.",
            "failure": "They argue about who gets it until you creep indoors.",
            "critical_failure": "You drop it in the wrong bin on the way. It's still a resignation.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "stress": "-L",
            },
            "failure_effects": {
                "stress": "-S",
            },
            "choice_sets": {
                "flags": [
                    "-member_neighbours",
                ],
            },
        },
    ],
}
