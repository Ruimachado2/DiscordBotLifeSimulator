# Lights Out

EVENT = {
    "id": "wx_power_cut_storm",
    "title": "Lights Out",
    "description": "A thunderstorm has taken the whole street's electricity. There is one candle, half a packet of biscuits and a long night ahead.",
    "options": [
        {
            "label": "Host the whole street",
            "description": "Bring your own chair.",
            "critical_success": "Songs, ghost stories and soup on a camping stove: they talk of it for years and leave presents.",
            "success": "A cosy, crowded evening and new friends.",
            "mild_success": "Three people come and one won't stop about fuses.",
            "mild_failure": "Nobody brings a chair.",
            "failure": "The candle catches the good cushion.",
            "critical_failure": "The singing turns into a fight about a hedge, in the dark, in your front room.",
            "effects": {
                "social": "+L",
                "happiness": "+S",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
            "money_lost": {
                "failure": "-S",
            },
            "standing": {
                "success": {
                    "neighbours": "+1",
                },
                "critical_success": {
                    "neighbours": "+2",
                },
                "critical_failure": {
                    "neighbours": "-2",
                },
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Fix the fuse box",
            "description": "By candlelight.",
            "critical_success": "You restore power to the entire road and the council sends a small payment and a certificate.",
            "success": "Click. Let there be light.",
            "mild_success": "You get the hall light back and nothing else.",
            "mild_failure": "It wasn't the fuses.",
            "failure": "A spark, a yelp and very curly hair.",
            "critical_failure": "You plunge the next street into darkness too, and they know it was you.",
            "effects": {
                "intelligence": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -20,
                "stress": 15,
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "standing": {
                "critical_success": {
                    "council": "+1",
                },
                "critical_failure": {
                    "neighbours": "-2",
                },
            },
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Read by the candle",
            "description": "Like the olden days.",
            "critical_success": "You finish a whole fat book and find a five-pound note being used as its bookmark.",
            "success": "A peaceful, golden evening.",
            "mild_success": "You read the same page seven times.",
            "mild_failure": "The candle goes out at the best bit.",
            "failure": "You burn your fringe a bit, leaning in.",
            "critical_failure": "The book turns out to be about storms that find people.",
            "effects": {
                "intelligence": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
        },
        {
            "label": "Go to bed",
            "description": "Nothing else to do.",
            "critical_success": "You sleep twelve magnificent hours and wake to find it all mended.",
            "success": "A sound night.",
            "mild_success": "The thunder keeps you half awake.",
            "mild_failure": "The lights all come on at three.",
            "failure": "You stub your toe on the way up.",
            "critical_failure": "You get into bed with the cat from two doors down, who objects.",
            "effects": {
                "health": "+S",
            },
            "failure_effects": {
                "stress": "+S",
                "health": "-XS",
            },
            "difficulty": "easy",
        },
    ],
}
