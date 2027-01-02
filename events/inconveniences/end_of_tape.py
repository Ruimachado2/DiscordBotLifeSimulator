# Ten minutes and no end.

EVENT = {
    "id": "small_end_of_tape",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "weight": 1.5,
    "title": "Where Does It Start?",
    "description": "The present is due in ten minutes. You can't find the end of the sellotape. You've been turning the roll for eight of them.",
    "options": [
        {
            "label": "Feel for it patiently",
            "description": "Fingernail, round and round.",
            "critical_failure": "You go round so long you miss the whole party.",
            "failure": "You find it, and it splits into a thin useless ribbon.",
            "mild_failure": "Found, with one minute left. The wrapping is crumpled.",
            "mild_success": "Found. The parcel looks good enough.",
            "success": "Found at once. Sharp corners.",
            "critical_success": "Found, and your wrapping is so fine they won't open it.",
            "effects": {
                "stress": "-S",
                "intelligence": "+S",
            },
            "checks": {
                "stress": -1,
            },
            "failure_effects": {
                "stress": "+M",
                "social": "-S",
            },
        },
        {
            "label": "Use plasters instead",
            "description": "They're sticky.",
            "critical_failure": "They think the present is injured, and so are their feelings.",
            "failure": "The plasters fall off in the car park.",
            "mild_failure": "It holds, and looks medical.",
            "mild_success": "A talking point.",
            "success": "They love it. Very original.",
            "critical_success": "An art dealer at the party buys the wrapping.",
            "effects": {
                "happiness": "+M",
            },
            "checks": {
                "happiness": 1,
            },
            "failure_effects": {
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
        {
            "label": "Hand it over unwrapped, proudly",
            "description": "Eco-friendly.",
            "critical_failure": "It still has the price on. A very low price.",
            "failure": "A long pause and a tight smile.",
            "mild_failure": "'Oh. It's a... yes.'",
            "mild_success": "They don't mind much.",
            "success": "They're relieved. So much less fuss.",
            "critical_success": "You start a movement. Wrapping paper is finished in this town.",
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
    ],
}
