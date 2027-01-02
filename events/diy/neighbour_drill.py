# The Borrowed Drill

EVENT = {
    "id": "diy_neighbour_drill",
    "faction": "neighbours",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Borrowed Drill",
    "conditions": {"cast": {"neighbour": "met"}},
    "description": "{neighbour} is at the door asking to borrow your drill. You have a drill. You're fairly sure the last thing lent to {neighbour} is still missing.",
    "options": [
        {
            "label": "Lend it",
            "description": "Be a good neighbour.",
            "critical_success": "{neighbour} returns it polished, with new bits and a casserole.",
            "success": "The drill comes back in one piece with a nod of thanks.",
            "mild_success": "It comes back eventually, smelling faintly of soup.",
            "mild_failure": "It comes back with the battery flat and the case gone.",
            "failure": "It comes back in a carrier bag, in several parts.",
            "critical_failure": "{neighbour} denies you ever owned a drill.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": "-M"},
            "sets": {"cast": {"neighbour": "+1"}, "rep": {"neighbours": "+1"}},
        },
        {
            "label": "Offer to do the hole yourself",
            "description": "Nobody else touches the drill.",
            "critical_success": "You do such a fine job that {neighbour} tells the whole street you're a genius.",
            "success": "One neat hole and a cup of tea.",
            "mild_success": "The hole's in the right wall, roughly.",
            "mild_failure": "You're kept for nine more holes.",
            "failure": "You drill through into the next room.",
            "critical_failure_effects": {"social": -20},
            "critical_failure": "You drill into {neighbour}'s prized barometer.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "intelligence": "+XS"},
            "money_lost": {"critical_failure": -130},
            "sets": {"cast": {"neighbour": "+1"}},
            "failure_sets": {"cast": {"neighbour": "-1"}},
        },
        {
            "label": "Pretend you're out",
            "conduct": "shifty",
            "description": "Lie flat behind the sofa.",
            "critical_success": "Perfect. {neighbour} goes away convinced you're a mysterious and busy person.",
            "success": "The knocking stops. You win.",
            "mild_success": "{neighbour} leaves a note saying 'I saw your feet'.",
            "mild_failure": "{neighbour} looks through the letterbox and you have to pretend to be asleep.",
            "failure": "You sneeze.",
            "critical_failure": "{neighbour} fears you've collapsed and fetches half the street.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_sets": {"cast": {"neighbour": "-1"}},
        },
        {
            "label": "Send them to the tool library",
            "description": "You know the place.",
            "critical_success": "{neighbour} has the time of their life there and tells the whole street you changed everything.",
            "success": "{neighbour} comes home with a drill and a membership card, thrilled.",
            "mild_success": "{neighbour} goes, and comes home with a ladder.",
            "mild_failure": "The woman on the desk asks {neighbour} about your record with sanders, for a long time.",
            "failure": "{neighbour} returns something late and has given your name to speak up for them.",
            "critical_failure": "{neighbour} is now 'being dealt with', and knows who sent them.",
            "conditions": {
                "happened": [
                    {
                        "event": "diy_tool_library",
                        "option": "volunteer_on_the_desk",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "sets": {"cast": {"neighbour": "+1"}},
            "failure_sets": {"cast": {"neighbour": "-1"}},
        },
        {
            "label": "Send Mr Grout round",
            "description": "He'd love to.",
            "critical_success": "Mr Grout does the job so beautifully that {neighbour} sends you round a thank-you in cash.",
            "success": "A perfect hole, and {neighbour} and Mr Grout are now friends.",
            "mild_success": "The hole is perfect. The talk about wood is very long.",
            "mild_failure": "Mr Grout sands the wall first.",
            "failure": "He won't leave until the whole room is smooth, and {neighbour} blames you.",
            "critical_failure": "He sands through into the next room.",
            "conditions": {
                "happened": [
                    {"event": "diy_grout_visit", "option": "just_give_him_tea", "outcome": "win"}
                ]
            },
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
