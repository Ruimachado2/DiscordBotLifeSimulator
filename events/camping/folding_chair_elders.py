# The Folding Chair Elders

EVENT = {
    "id": "camp_folding_chair_elders",
    "stages": ["adult", "senior"],
    "title": "The Folding Chair Elders",
    "description": "Every evening the oldest campers set out their folding chairs in a solemn row and watch people struggle. There is one empty space.",
    "options": [
        {
            "label": "Set down your chair",
            "description": "Claim your place among them.",
            "critical_success": "They rise as one. You're given the middle spot, the good flask and the final say on all tent pegs.",
            "success": "They shuffle up and pass you a mint. You're in.",
            "mild_success": "You're allowed on the end, on probation.",
            "mild_failure": "Your chair is the wrong sort. They're too polite to say, but they look.",
            "failure": "Your chair folds up with you in it. It's the best entertainment they've had since August.",
            "critical_failure": "You've sat in the space kept for someone called Old Ted. The silence lasts the whole holiday.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "social": "-S",
            },
            "sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
        },
        {
            "label": "Give them a show",
            "description": "Struggle magnificently with a windbreak.",
            "critical_success": "They score you ten, ten, ten and pass a hat round. A career high.",
            "success": "Your windbreak routine gets a ripple of applause and a humbug.",
            "mild_success": "A six and a half. Room to grow.",
            "mild_failure": "You accidentally put it up perfectly. They're bored.",
            "failure": "You hit yourself with the mallet and they ask you to do it again.",
            "critical_failure": "You drive a peg through your own flip-flop and the foot inside it.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+XS",
            },
            "failure_effects": {
                "health": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Start a rival row",
            "description": "Deckchairs. Across the path.",
            "critical_success": "Your row is younger, louder and has better snacks. The Elders sue for peace.",
            "success": "Two others join you. It's a cold war with crisps.",
            "mild_success": "One person joins, then nips over to their side for a mint.",
            "mild_failure": "Your deckchair takes all evening to unfold.",
            "failure": "Their row tells your row it's sat downwind of the toilets. It is.",
            "critical_failure": "The warden rules your row a fire hazard and confiscates your deckchair and a deposit.",
            "difficulty": "hard",
            "checks": {
                "social": 1,
                "happiness": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "flags": ["mood_insufferable"],
            },
        },
    ],
}
