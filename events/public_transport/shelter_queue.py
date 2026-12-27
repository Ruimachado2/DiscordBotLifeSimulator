# Who Was Here First

EVENT = {
    "id": "bus_shelter_queue",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Who Was Here First",
    "description": "There has been no bus for fifty minutes and the shelter has formed a government. You are being accused of pushing in by a woman with a tartan trolley.",
    "options": [
        {
            "label": "Argue your case",
            "description": "You have been here since the crisp packet blew past.",
            "critical_success": "Your speech is so fine that the shelter elects you permanent head of the queue.",
            "success": "The shelter finds in your favour. The trolley retreats.",
            "mild_success": "You keep your place, but lose the bench.",
            "mild_failure": "You're sent behind a man who only arrived for the shade.",
            "failure": "The shelter rules against you, and remembers.",
            "critical_failure": "You end up wheeling her trolley home for her as a punishment, up the big hill.",
            "checks": {
                "social": 1,
                "intelligence": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "bus_route_with_your_name",
                                "option": "cut_the_ribbon",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You point at your own name on the sign. The shelter finds in your favour and the trolley retreats.",
                    "failure": "'Just because you've got a bus route,' says the shelter, and rules against you.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "bus_gutter_queue",
                                "option": "run_a_gutter_clinic",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Half the shelter has had its gutters diagnosed by you. It finds in your favour at once.",
                    "failure": "Somebody remembers your gutter clinic and disagreed with the verdict. The shelter rules against you.",
                },
            ],
        },
        {
            "label": "Let her go ahead",
            "description": "Life is short.",
            "critical_success": "She turns out to run the best sweet stall in town and fills your pockets for good.",
            "success": "She is won over completely and gives you a humbug.",
            "mild_success": "She takes your place and, with it, the last seat on the bus.",
            "mild_failure": "She lets all her friends in as well.",
            "failure": "The bus fills up with her relations and pulls away.",
            "critical_failure": "Word spreads that you're a soft touch. People now join the queue simply to get in front of you.",
            "difficulty": "easy",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "stress": "-S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
        },
        {
            "label": "Stare her down",
            "description": "You do not blink.",
            "critical_success": "She blinks, then salutes. Three boroughs hear of your eyes.",
            "success": "A long silence, and she concedes.",
            "mild_success": "A draw. You both board at exactly the same time and jam in the door.",
            "mild_failure": "You blink. It was the wind.",
            "failure": "She stares right through you until you go and wait at the next stop.",
            "critical_failure": "She does not blink, has not blinked since 1970 and follows you into your dreams.",
            "checks": {
                "stress": -1,
            },
            "conditions": {
                "personality": {
                    "daring": {
                        "min": 1,
                    },
                },
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "happiness": "-M",
            },
            "critical_success_sets": {
                "flags": ["mood_pumped"],
            },
        },
    ],
}
