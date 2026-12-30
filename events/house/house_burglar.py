# A burglary, with notes.

EVENT = {
    "id": "house_burglar",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "living": [
            "shared",
            "own_place",
        ],
    },
    "weight": 0.8,
    "title": "The Burglar Left Notes",
    "description": "You've been burgled. Not much is missing, but there are sticky notes everywhere. One on the lamp says 'no'. One on the curtains says 'why?'",
    "options": [
        {
            "label": "Ring Inspector Dimmock",
            "description": "Report it properly.",
            "critical_success": "Everything comes back, along with a reward for a case you solved by accident.",
            "success": "Everything is back by the weekend.",
            "mild_success": "He finds some of your things in a hedge.",
            "mild_failure": "He takes a statement, mostly about his lunch.",
            "failure": "He agrees with the note about the curtains, and nothing else happens.",
            "critical_failure": "He eats your biscuits, loses the notes and arrests your coat rack.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
                "failure": "-XS",
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
        {
            "label": "Redecorate",
            "description": "They had a point.",
            "critical_success": "A new note appears: 'lovely'. Your things are stacked underneath it.",
            "success": "A triumph. You sleep soundly.",
            "mild_success": "It's much better. You hate that they were right.",
            "mild_failure": "Halfway through, you run out of enthusiasm.",
            "failure": "You spend a lot and it looks exactly the same.",
            "critical_failure": "The burglar returns to say it's worse, and takes the new lamp.",
            "effects": {
                "money": "-M",
                "happiness": "+M",
            },
            "failure_effects": {
                "happiness": "-M",
            },
        },
        {
            "label": "Wait up with a saucepan",
            "description": "They'll be back.",
            "critical_success": "You catch them, and they're so sorry they do your decorating.",
            "success": "You catch them in the act. They hand it all back, sheepishly.",
            "mild_success": "A shadow sees the saucepan and thinks better of it.",
            "mild_failure": "You wait all night and catch a cold.",
            "failure": "You fall asleep. They borrow the saucepan.",
            "critical_failure": "You hit the milk float.",
            "effects": {
                "happiness": "+M",
                "stress": "+S",
            },
            "failure_effects": {
                "health": "-S",
            },
            "checks": {
                "health": 1,
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
    ],
}
