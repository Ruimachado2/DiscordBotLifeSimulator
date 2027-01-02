# Mr Pemberton has been keeping records of the howling.

EVENT = {
    "id": "neighbour_howl_log",
    "title": "The Howl Log",
    "description": "{neighbour} is at your door with a thick folder. 'Howling,' he says, turning the marked pages. 'Fourteenth, 2.06am. Fifteenth, 2.06am and 2.40. I have charts.'",
    "forms": ["werewolf"],
    "weight": 3,
    "conditions": {
        "cast": {
            "neighbour": "met",
        },
    },
    "options": [
        {
            "label": "Blame a passing dog",
            "conduct": "shifty",
            "description": "A large one. With your voice.",
            "critical_failure": "You bark to show him what the dog sounds like. It sounds exactly like the howling.",
            "failure": "He asks the dog's name. You give your own.",
            "mild_failure": "He writes 'claims dog' and underlines it.",
            "mild_success": "He'll keep an eye out for this dog.",
            "success": "He apologises, and starts a second folder for the dog.",
            "critical_success": "He is so convinced that he gives you a biscuit for the dog's trouble.",
            "checks": {
                "intelligence": 1,
            },
            "failure_sets": {
                "cast": {
                    "neighbour": "-1",
                },
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": 20,
            },
        },
        {
            "label": "Offer set howling hours",
            "key": "offer_to_howl_to_a_timetable",
            "description": "Never after nine.",
            "critical_failure": "You get carried away agreeing and howl in his face.",
            "failure": "He says the timetable needs council approval.",
            "mild_failure": "He accepts, then times you with a stopwatch.",
            "mild_success": "Weekends only. He can live with that.",
            "success": "He draws up a timetable and seems happier than you've ever seen him.",
            "critical_success": "He asks, shyly, whether he might join in on Sundays.",
            "checks": {
                "social": 1,
            },
            "sets": {
                "cast": {
                    "neighbour": "+1",
                },
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
    ],
}
