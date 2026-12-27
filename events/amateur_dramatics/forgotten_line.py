# The Line Has Gone

EVENT = {
    "id": "play_forgotten_line",
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Line Has Gone",
    "description": "You're centre stage. The other actor has finished. Everyone is looking at you, and where your line used to be there is only the sound of a kettle.",
    "options": [
        {
            "label": "Ad-lib",
            "description": "Say something, anything.",
            "critical_success": "What comes out is so much better than the script that it's printed in the next edition.",
            "success": "You bluff beautifully and nobody knows but the author.",
            "mild_success": "You say something about the weather and it gets you to the next cue.",
            "mild_failure": "You recite a bus timetable with feeling.",
            "failure": "You say 'Anyway' three times and leave.",
            "critical_failure": "You reveal the ending in act one. People go home.",
            "checks": {
                "intelligence": 1,
                "stress": -1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
        },
        {
            "label": "Stare meaningfully",
            "description": "Call it a dramatic pause.",
            "critical_success": "The pause lasts two minutes and is called the finest thing ever seen in the Scout hut.",
            "success": "The audience holds its breath. The line comes back.",
            "mild_success": "It works for a while, then someone coughs.",
            "mild_failure": "The prompter shouts the line so loudly the baby at the back wakes.",
            "failure": "Your eyes water and they think you've been taken ill.",
            "critical_failure": "Someone from first aid comes on stage with a blanket.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
            },
            "difficulty": "hard",
        },
        {
            "label": "Ask for a prompt",
            "description": "There's no shame in it.",
            "critical_success": "You ask so charmingly that the audience shouts it for you, and joins in for the rest of the night.",
            "success": "The prompter delivers. On you go.",
            "mild_success": "She gives you the wrong line, but it's close.",
            "mild_failure": "The prompter has gone for a wee.",
            "failure": "She reads you the stage directions and you say them.",
            "critical_failure": "She reads you her shopping list and you deliver it as your dying words.",
            "effects": {
                "stress": "-S",
            },
            "difficulty": "easy",
        },
    ],
}
