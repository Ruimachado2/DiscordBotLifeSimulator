# Underwater

EVENT = {
    "id": "ail_blocked_ear",
    "title": "Blocked Ear",
    "description": "One ear has shut. You can hear your own chewing in tremendous detail and nothing whatsoever from the left.",
    "options": [
        {
            "label": "Have it washed out",
            "key": "have_it_syringed",
            "description": "At the doctor's.",
            "critical_success": "Out comes a plug of wax the size of a big bean, and you can suddenly hear money drop. You pick some up.",
            "success": "Pop. The world comes back in full colour.",
            "mild_success": "It's better, though a bit whistly.",
            "mild_failure": "They say to use drops and come back in a fortnight.",
            "failure": "It makes you so dizzy you hug the receptionist.",
            "critical_failure": "The other ear closes in sympathy.",
            "effects": {
                "health": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -15,
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
        },
        {
            "label": "Hop on one leg with your head on one side",
            "description": "Gravity should do it.",
            "critical_success": "Something shifts, and you discover you're remarkably good at hopping.",
            "success": "A warm trickle, then sound.",
            "mild_success": "A faint crackle of hope.",
            "mild_failure": "You hop into the sideboard.",
            "failure": "You turn your ankle.",
            "critical_failure": "You hop down three stairs, not on purpose.",
            "effects": {
                "health": "+S",
                "fitness": "+S",
            },
            "failure_effects": {
                "health": -20,
            },
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
        },
        {
            "label": "Just turn the good side to people",
            "description": "Manage it.",
            "critical_success": "You hear only the kind things for a week and it does you the world of good.",
            "success": "It's quite restful.",
            "mild_success": "You miss the odd word.",
            "mild_failure": "You agree to something without hearing it.",
            "failure": "People think you're ignoring them.",
            "critical_failure": "You nod cheerfully through some very bad news.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "social": "-M",
                "stress": "+S",
            },
            "difficulty": "easy",
        },
        {
            "label": "Dig about with a hair clip",
            "key": "dig_about_with_a_hairgrip",
            "description": "Against all advice.",
            "critical_success": "By very good luck it works perfectly, and you decide the hair clip is a lucky one.",
            "success": "You get away with it.",
            "mild_success": "You get out a little and stop while you can.",
            "mild_failure": "Ouch. No change.",
            "failure": "You push it further in.",
            "critical_failure_effects": {"health": -30},
            "critical_failure": "You do real damage and have to be rushed round, hairgrip and all.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "health": -25,
                "stress": 15,
            },
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
        },
    ],
}
