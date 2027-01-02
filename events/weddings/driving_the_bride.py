# The Wedding Car

EVENT = {
    "id": "wed_wedding_car",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "experiences": ["-driving"],
    },
    "weight": 4,
    "title": "The Wedding Car",
    "description": "A friend's wedding is in three weeks and the driver has pulled out. The couple look at you with enormous, pleading eyes.",
    "options": [
        {
            "label": "Learn in three weeks",
            "description": "A very quick course. Try not to crash.",
            "critical_success": "You pass with days to spare and deliver the couple so smoothly that the flowers don't wobble.",
            "success": "You pass, and drive the happy couple to the church with ribbons flying.",
            "mild_success": "You pass at the last moment and drive there at twelve miles an hour. They're only a bit late.",
            "mild_failure": "You fail on the roundabout and a taxi takes them.",
            "failure": "You fail so early that the instructor suggests a horse.",
            "critical_failure": "You reverse the practice car into the church noticeboard.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "happiness": "+L",
                "stress": "+S",
                "money": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Ask an expert to coach you",
            "key": "ask_an_old_hand_to_coach_you",
            "description": "Free, for cake.",
            "critical_success": "Your coach is an ex-rally driver. You pass, and take the corners beautifully.",
            "success": "You pass after many evenings in the supermarket car park.",
            "mild_success": "You pass, though your coach now has a twitch.",
            "mild_failure": "You never get out of second gear.",
            "failure": "You and your coach stop speaking.",
            "critical_failure_effects": {"social": -20},
            "critical_failure": "The car rolls gently into the duck pond with both of you in it.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "happiness": "+M",
                "social": "+M",
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "failure_effects": {
                "stress": 20,
            },
        },
        {
            "label": "Pull them with a two-seat bike",
            "key": "tow_them_by_tandem",
            "description": "Try a different idea.",
            "critical_success": "The photographs go round the world. The couple have never been happier.",
            "success": "You pedal them there on a trailer in great style.",
            "mild_success": "You get there, sweating through your best clothes.",
            "mild_failure": "A hill defeats you.",
            "failure": "The trailer comes loose.",
            "critical_failure": "You deliver the bride to the wrong wedding.",
            "effects": {
                "fitness": "+M",
                "happiness": "+S",
            },
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
            "failure_effects": {
                "stress": 15,
                "health": "-XS",
            },
        },
        {
            "label": "Say you can't",
            "description": "Honesty is cheaper.",
            "critical_success": "They find a little milk van and say it was the best bit of the day.",
            "success": "They understand and sort a lift.",
            "mild_success": "They understand, eventually.",
            "mild_failure": "You were going to do a reading. Now you look after the coats.",
            "failure": "Your invitation is changed to the evening party only.",
            "critical_failure": "You're seated with the caterers.",
            "effects": {
                "stress": "-S",
            },
            "conduct": "honest",
            "difficulty": "easy",
        },
    ],
}
