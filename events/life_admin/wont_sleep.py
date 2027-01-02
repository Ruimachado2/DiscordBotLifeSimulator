# Broken nights.

EVENT = {
    "id": "life_wont_sleep",
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {
        "children": {
            "min": 1,
        },
    },
    "title": "Three in the Morning",
    "description": "{child} has decided that sleep is for other people. It's three in the morning. {child} would like to discuss ducks.",
    "options": [
        {
            "label": "Sit up and discuss ducks",
            "description": "All of them.",
            "critical_success": "You'll remember this night for ever, fondly.",
            "success": "A quiet, lovely chat, and sleep for both.",
            "mild_success": "An hour of ducks, then peace.",
            "mild_failure": "{child} falls asleep at five. You don't.",
            "failure": "There are more kinds of duck than you knew. Far more.",
            "critical_failure": "Dawn finds you both crying about ducks.",
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
                "health": "-XS",
            },
        },
        {
            "label": "Sing until it stops",
            "description": "You know one song.",
            "critical_success": "Asleep at once, and the neighbour records your song because it's beautiful.",
            "success": "Asleep at once.",
            "mild_success": "The nineteenth verse works.",
            "mild_failure": "You fall asleep first.",
            "failure": "{child} asks you to stop, then stays up to make sure.",
            "critical_failure": "You wake the whole street, who have requests.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": 15,
            },
            "standing": {
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
            "checks": {
                "happiness": 1,
            },
        },
        {
            "label": "Pretend to be asleep",
            "description": "Snore convincingly.",
            "critical_success": "Your acting is so good you actually drop off, and so does {child}.",
            "success": "Utterly convincing. {child} gives up.",
            "mild_success": "It half works.",
            "mild_failure": "You get twenty minutes.",
            "failure": "An eyelid is lifted. You've been found out.",
            "critical_failure": "You're woken with a felt-tip moustache already in place.",
            "effects": {
                "health": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
