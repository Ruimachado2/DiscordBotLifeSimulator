# A car alarm with stamina

EVENT = {
    "id": "ail_sleepless_week",
    "title": "The Alarm",
    "weight": 3,
    "description": "A car alarm down the road has been going off every nine minutes for six nights. You can hear it when it isn't going. You think you may be able to see it.",
    "options": [
        {
            "label": "Go and have it out with the owner",
            "description": "In your dressing gown.",
            "critical_success": "They're mortified, fix it on the spot and bring you a lasagne.",
            "success": "A firm word and the night is silent.",
            "mild_success": "They promise to look at it. It only goes off twice more.",
            "mild_failure": "Nobody answers. You stand in the drizzle knocking.",
            "failure": "A shouting match wakes the whole street, and you shake for days.",
            "critical_failure": "The owner sets the alarm off on purpose, all week. You come apart at the seams.",
            "checks": {"social": 1},
            "effects": {"stress": "-L", "social": "+S"},
            "failure_effects": {"stress": "+XL", "health": "-S"},
        },
        {
            "label": "Stuff your ears and endure",
            "description": "Mind over matter.",
            "critical_success": "You reach a state of total calm that monks would envy.",
            "success": "The earplugs hold and you sleep.",
            "mild_success": "You doze between blasts.",
            "mild_failure": "An earplug goes missing somewhere worrying.",
            "failure": "No sleep at all. You pour tea into your shoe.",
            "critical_failure": "After a tenth night awake you walk into a door and then weep at a spoon.",
            "checks": {"stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+XL", "health": "-L"},
        },
        {
            "label": "Sleep in the shed",
            "description": "It's further away.",
            "critical_success": "The shed is silent and cosy. You may never go back indoors.",
            "success": "You sleep like a log among the flowerpots.",
            "mild_success": "You sleep, with a rake for company.",
            "mild_failure": "The alarm carries perfectly to the shed.",
            "failure": "It's freezing and you wake with a chest like a bag of gravel.",
            "critical_failure": "The shelf of paint tins comes down on you at four in the morning.",
            "checks": {"health": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"health": "-L", "stress": "+M"},
        },
        {
            "label": "Sleep in the surgery waiting room",
            "description": "That chair never let you down.",
            "critical_success": "You sleep the clock round in your old chair and wake brand new.",
            "success": "The radiator, the slow clock, the chair. Bliss.",
            "mild_success": "You get an hour before someone's cough starts up.",
            "mild_failure": "Your chair is taken.",
            "failure": "They recognise you and make you sit on the stool.",
            "critical_failure": "You wake after closing with a car alarm going off outside this window too.",
            "conditions": {
                "happened": [
                    {"event": "wait_long_wait_nap", "option": "have_a_proper_nap", "outcome": "win"}
                ]
            },
            "effects": {"stress": "-M", "health": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
