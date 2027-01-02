# The Milkman Needs Cover

EVENT = {
    "id": "home_milk_float",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "experiences": ["-driving"],
    },
    "weight": 3,
    "title": "The Milkman Needs Cover",
    "description": "The milkman has gone to see his sister. His electric float is outside, and so is a note: ANYONE WILLING TO LEARN?",
    "options": [
        {
            "label": "Learn on the float",
            "description": "Top speed: a fast walk.",
            "critical_success": "Every bottle arrives intact. The milkman pays for your test and you pass with ease.",
            "success": "You learn on the round, pass your test and get a few pounds for your trouble.",
            "mild_success": "You pass your test eventually, and only the semi-skimmed suffers.",
            "mild_failure": "You and the float do not get on. You finish the round on foot.",
            "failure": "You drop two crates.",
            "critical_failure": "The float rolls downhill on its own with you running after it. At the bottom it reverses. It has never reversed before.",
            "deadly": "Run over by a runaway milk float they were trying to learn on",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "happiness": "+M",
                "fitness": "+S",
                "money": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
            },
        },
        {
            "label": "Just deliver on foot",
            "description": "No licence needed.",
            "critical_success": "The fastest round on record.",
            "success": "The street gets its milk.",
            "mild_success": "Some people get yoghurt.",
            "mild_failure": "You're still delivering at teatime.",
            "failure": "You slip on the step at number three.",
            "critical_failure": "You wake the whole street at four with a crash of bottles.",
            "effects": {
                "fitness": "+M",
                "social": "+S",
            },
            "checks": {
                "fitness": 1,
            },
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
                "critical_failure": {
                    "neighbours": "-2",
                },
            },
        },
        {
            "label": "Recruit your little brother",
            "description": "More hands to help.",
            "critical_success": "He's brilliant at it and asks for nothing but a chocolate milk.",
            "success": "You get it done in half the time.",
            "mild_success": "He drinks some of the stock.",
            "mild_failure": "He goes home after one bottle.",
            "failure": "He hides the yoghurt.",
            "critical_failure": "He tells the whole family you made him carry everything.",
            "effects": {
                "social": "+S",
                "happiness": "+S",
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Ignore the note",
            "key": "turn_the_note_over",
            "description": "Not your job.",
            "critical_success": "A spare pint appears on your step as thanks for minding your own business.",
            "success": "A restful morning.",
            "mild_success": "Black tea.",
            "mild_failure": "No milk anywhere.",
            "failure": "The float is parked against your door.",
            "critical_failure": "The whole street thinks you said yes and is waiting for their milk.",
            "effects": {
                "stress": "-S",
            },
            "standing": {
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
            "difficulty": "easy",
        },
    ],
}
