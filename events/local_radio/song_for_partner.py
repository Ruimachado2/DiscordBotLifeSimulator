# A Song for {partner}

EVENT = {
    "id": "radio_song_for_partner",
    "stages": ["young_adult", "adult", "senior"],
    "title": "A Song for {partner}",
    "description": "Puddle FM's Lovers' Hour is short of lovers. The host is begging for anyone at all to dedicate a song, and you have a {partner} who isn't busy.",
    "conditions": {
        "partner": ["dating", "married"],
    },
    "options": [
        {
            "label": "Make a heartfelt speech",
            "description": "Live, to everyone.",
            "critical_success": "Half the town cries into its cocoa. {partner} can't speak for a full minute.",
            "success": "{partner} is thrilled and tells everyone at the shop.",
            "mild_success": "Sweet, though you forget the date you met.",
            "mild_failure": "You get very romantic and {partner} is so embarrassed they hide under a cushion.",
            "failure": "You tell the story {partner} asked you never to tell.",
            "critical_failure": "You get {partner}'s name wrong, live, and there's no explaining it.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "happiness": "-M",
                "stress": "+S",
            },
            "sets": {
                "flags": ["mood_in_love"],
            },
        },
        {
            "label": "Request their most hated song",
            "description": "A joke between you.",
            "critical_success": "{partner} laughs until they fall off the sofa. Best joke of the year.",
            "success": "A good groan, then a kiss.",
            "mild_success": "A groan, and no kiss.",
            "mild_failure": "It isn't your joke after all. You've mixed up the song.",
            "failure": "{partner} doesn't speak until the news.",
            "critical_failure": "The station plays it every hour all week, and {partner} knows whom to thank.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+XS",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Switch off and dance instead",
            "description": "No audience needed.",
            "critical_success": "A perfect quiet evening that you'll both remember for years.",
            "success": "Much better than the radio.",
            "mild_success": "Nice, though you tread on toes.",
            "mild_failure": "Neither of you can think of a tune.",
            "failure": "You spin around and knock over a lamp.",
            "critical_failure": "You both put your backs out and lie on the floor listening to Lovers' Hour after all.",
            "difficulty": "easy",
            "effects": {
                "happiness": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-XS",
            },
            "money_lost": {
                "failure": "-XS",
            },
        },
    ],
}
