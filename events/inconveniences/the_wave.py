# It wasn't for you.

EVENT = {
    "id": "small_the_wave",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "weight": 1.5,
    "title": "Not For You",
    "description": "Someone across the street waved. You waved back with your whole arm. They were waving at the person behind you.",
    "options": [
        {
            "label": "Turn it into a stretch",
            "description": "Nothing to see here.",
            "critical_failure": "You stretch so hard something clicks and stays clicked.",
            "failure": "Nobody believes in the stretch. Nobody.",
            "mild_failure": "Half a stretch, half a wave. All awkward.",
            "mild_success": "Most of them believe it.",
            "success": "A perfect stretch, good enough for the Olympics.",
            "critical_success": "Passers-by join in. You've started a morning class.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
                "health": "-XS",
            },
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Keep on waving",
            "key": "commit_to_the_wave",
            "description": "For ever, if need be.",
            "critical_failure": "You're still waving at dusk. A bus stops for you. Then another.",
            "failure": "They both stare until your arm gives in.",
            "mild_failure": "A wave back, out of pity.",
            "mild_success": "They wave back, confused.",
            "success": "You've made two new friends.",
            "critical_success": "The whole street waves. It's in the local paper.",
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
            },
        },
        {
            "label": "Move house",
            "description": "Or at least cross the road.",
            "critical_failure": "You cross into a puddle, in front of both of them.",
            "failure": "They're going your way. Both of them.",
            "mild_failure": "You hide in a shop that only sells buttons, and buy one.",
            "mild_success": "You take the long way home.",
            "success": "Gone before anyone noticed.",
            "critical_success": "You find a shortcut you'll use for life.",
            "effects": {
                "stress": "-XS",
            },
            "money_lost": {
                "mild_failure": "-XS",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
    ],
}
