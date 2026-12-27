# Geese on Pitch Four

EVENT = {
    "id": "camp_geese_on_pitch_four",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Geese on Pitch Four",
    "description": "You return from the tap to find five geese sitting in a circle on your pitch. They have a booking form. It looks genuine.",
    "options": [
        {
            "label": "Show your own booking",
            "description": "Two can play at paperwork.",
            "critical_success": "Yours has a stamp and theirs doesn't. They bow, leave, and pay you a small sum for the inconvenience.",
            "success": "They compare forms at length, concede and waddle to pitch five.",
            "mild_success": "You agree to share. They get the flat half.",
            "mild_failure": "They eat your booking form while keeping eye contact.",
            "failure": "It turns out you're booked for next week.",
            "critical_failure": "They find a fault in your form and have you removed by the warden, who is visibly afraid of them.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Shoo them",
            "description": "Flap your coat. Be big.",
            "critical_success": "You're so big that they make you an honorary large thing and guard your tent all week.",
            "success": "Off they go, muttering. The pitch is yours.",
            "mild_success": "Four leave. One stays in your porch, staring.",
            "mild_failure": "They don't move. You stand there flapping until you feel silly.",
            "failure": "They honk for reinforcements and you spend the night in the recycling area.",
            "critical_failure": "You're chased round the whole field twice while campers rate your form out of ten.",
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "fitness": "+XS",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
        },
        {
            "label": "Offer them the pitch",
            "description": "Some fights aren't worth it.",
            "critical_success": "They're moved by your manners and leave a single golden-looking egg cup, which a collector buys.",
            "success": "They accept gravely. The warden gives you a much better pitch.",
            "mild_success": "You move beside the bins. It's peaceful, if fragrant.",
            "mild_failure": "They accept the pitch, and then your chair.",
            "failure": "They take the pitch, the tent and your good socks.",
            "critical_failure": "They assume you come with it, and make you fetch water until Sunday.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
    ],
}
