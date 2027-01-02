# A Caller on Line Two

EVENT = {
    "id": "radio_goose_caller",
    "faction": "geese",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "A Caller on Line Two",
    "description": "The host of the farming hour has put you on the spare headphones. Line two is a goose. It has been holding for some time and it has points to make.",
    "options": [
        {
            "label": "Translate as best you can",
            "description": "Honk by honk.",
            "critical_success": "Your translation is so faithful that the geese declare you a friend of the flock.",
            "success": "You manage to explain the main point: it's about the pond. The goose seems satisfied.",
            "mild_success": "You manage half. The other half sounds rude.",
            "mild_failure": "You translate a complaint as a recipe.",
            "failure": "You honk something back that turns out to be a challenge.",
            "critical_failure": "You insult its king, live, in fluent goose.",
            "checks": {
                "social": 1,
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "intelligence": "+M",
                "social": "+M",
            },
            "failure_effects": {
                "stress": 20,
            },
            "critical_failure_sets": {
                "flags": ["mood_paranoid"],
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "swim_goose_in_the_pool",
                                "option": "share_the_lane_politely",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "It recognises your voice from lane four and slows down for you. It's about the pond. The goose seems satisfied.",
                    "failure": "It recognises you from the swimming baths and is very cheeky with you. What you honk back turns out to be a challenge.",
                },
            ],
        },
        {
            "label": "Offer it a song",
            "description": "Calm it down.",
            "critical_success": "The goose hums along and hangs up happy. The station's pond problem ends overnight.",
            "success": "A wise choice. The line goes quiet and content.",
            "mild_success": "It accepts, then asks for another.",
            "mild_failure": "It doesn't care for the song.",
            "failure": "It thinks you are making fun of it with the song.",
            "critical_failure": "Forty geese arrive on the stairs before the first chorus ends.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
                "health": "-XS",
            },
        },
        {
            "label": "Put it on hold",
            "description": "Indefinitely.",
            "critical_success": "It's still holding, happily. It enjoys the hold music more than anything.",
            "success": "Crisis postponed. The host buys you a doughnut.",
            "mild_success": "It waits, and you don't like the feeling.",
            "mild_failure": "It hangs up and rings your own phone.",
            "failure": "It comes round to the studio in person.",
            "critical_failure": "It waits outside the building until you come out. It has sandwiches.",
            "difficulty": "easy",
            "effects": {
                "stress": "-XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
