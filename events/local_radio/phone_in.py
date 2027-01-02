# You're Live on Puddle FM

EVENT = {
    "id": "radio_phone_in",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "You're Live on Puddle FM",
    "description": "Puddle FM broadcasts from a room above the carpet shop. Today's phone-in is Are Hedges Too Tall, and the lines are completely silent. You ring.",
    "options": [
        {
            "label": "Give a passionate speech",
            "description": "Down with tall hedges.",
            "critical_success": "Your speech is so moving that people cut their hedges all over the county. The station plays it at New Year.",
            "success": "The host says it's the best call since the pigeon. Listeners ring in to agree.",
            "mild_success": "A strong start, though you forget what you were saying when you get to one kind of hedge.",
            "mild_failure": "You say 'um' for most of your airtime.",
            "failure": "Your neighbours with tall hedges are all listening.",
            "critical_failure": "You swear live on air. The station is silent for a long, long moment.",
            "critical_failure_effects": {"social": -35},
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "sets": {
                "rep": {
                    "council": "+1",
                },
            },
            "failure_sets": {
                "rep": {
                    "neighbours": "-1",
                },
            },
            "critical_success_sets": {
                "flags": ["mood_viral"],
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "net_apostrophe_crusade",
                                "option": "double_down",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You speak with the same strong feeling you had about the greengrocer's apostrophe. Listeners ring in to agree.",
                    "failure": "A caller points out that you're the apostrophe person, and your neighbours with tall hedges are all listening.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "radio_empty_dishes",
                                "option": "hold_a_second_street_supper",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Everyone who ate at your second street supper rings in to agree. The host can't get a word in.",
                    "failure": "A caller says you should stick to suppers, and she should know, as she brought a trifle.",
                },
            ],
        },
        {
            "label": "Defend the hedge",
            "description": "Somebody has to.",
            "critical_success": "A hedge society sends you a lifetime membership and a very fine pair of shears.",
            "success": "You make a moving case. The host changes his mind on air.",
            "mild_success": "A fair point, ruined slightly by your kettle boiling.",
            "mild_failure": "You're cut off for the travel news.",
            "failure": "A caller called Maureen destroys your argument, piece by piece.",
            "critical_failure": "Maureen follows it up in person, at your door, with clippings.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Lose your nerve and request a song",
            "description": "Anything at all.",
            "critical_success": "Your song turns out to be the host's favourite. He weeps and posts you a station mug.",
            "success": "He plays it straight away, with a dedication to you.",
            "mild_success": "He plays something quite like it.",
            "mild_failure": "He plays a different song and insists it's the one.",
            "failure": "He plays your song at double speed by mistake and blames you.",
            "critical_failure": "He asks you to sing it because they haven't got it. You do.",
            "difficulty": "easy",
            "effects": {
                "happiness": "+S",
            },
        },
    ],
}
