# Whose Shoes

EVENT = {
    "id": "swim_wrong_shoes",
    "title": "Whose Shoes",
    "description": "You've come out of the changing cubicle to find your shoes gone and a pair of gleaming golden slippers in their place, two sizes too big.",
    "options": [
        {
            "label": "Wear the golden slippers",
            "description": "Flap home.",
            "critical_success": "They're lucky slippers: you find a banknote on every corner and nobody wants them back.",
            "success": "People bow slightly. You could get used to this.",
            "mild_success": "They're comfortable, if noisy.",
            "mild_failure": "You lose one in the car park.",
            "failure": "You trip down the front steps in front of the bus queue.",
            "critical_failure": "The owner is the mayor's aunt, and she wants them and an apology.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "standing": {
                "critical_failure": {
                    "council": "-1",
                },
            },
            "conduct": "selfish",
        },
        {
            "label": "Hand them in",
            "description": "And ask after your own.",
            "critical_success": "The grateful owner of the golden slippers arrives with your shoes, polished, and a very generous reward.",
            "success": "Your shoes turn up in the next cubicle.",
            "mild_success": "You go home in paper overshoes, but yours follow by post.",
            "mild_failure": "The lost property man writes it all down for an hour.",
            "failure": "You walk home in wet socks.",
            "critical_failure": "Both pairs vanish from lost property and you're billed for the slippers.",
            "critical_success_effects": {"money": 200},
            "effects": {
                "social": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": 20,
                "health": "-XS",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {"critical_failure": -140},
            "conduct": "honest",
        },
        {
            "label": "Track down your shoes",
            "description": "Follow the wet prints.",
            "critical_success": "You solve the whole case, reunite six pairs and get a season's free swimming and a fiver.",
            "success": "The prints lead to a very apologetic man at the bus stop.",
            "mild_success": "You find one shoe.",
            "mild_failure": "The prints lead back to you.",
            "failure": "You burst in on the wrong cubicle.",
            "critical_failure": "The prints lead into the plant room, where the door shuts behind you and the big pump takes an interest. You go round the whole system and arrive in the shallow end, too late.",
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "social": "-S",
                "stress": 15,
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "deadly": "Followed wet footprints into the plant room",
        },
        {
            "label": "Go home barefoot",
            "description": "It's good for the soles.",
            "critical_success": "The walk is so bracing that you feel wonderful, and you find a pound at every kerb.",
            "success": "A healthy, tingling stroll.",
            "mild_success": "Only a little gravel.",
            "mild_failure": "The pavement is freezing.",
            "failure": "You tread on something nobody should.",
            "critical_failure": "You cut your foot and hop the last mile.",
            "effects": {
                "fitness": "+S",
                "health": "+XS",
            },
            "failure_effects": {
                "health": -20,
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "difficulty": "easy",
            "critical_failure_effects": {"health": -15},
        },
    ],
}
