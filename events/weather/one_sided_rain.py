# Rain on Your Side of the Road

EVENT = {
    "id": "wx_one_sided_rain",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Rain on Your Side of the Road",
    "description": "It is pouring on your side of the street. The other side is in glorious sunshine, and the people over there are being quite unbearable about it.",
    "options": [
        {
            "label": "Cross over",
            "description": "Simple.",
            "critical_success": "You step into the sun to find a fête in progress, with a prize for the thousandth visitor. That's you.",
            "success": "Warm, dry and welcomed with a deckchair.",
            "mild_success": "The line moves as you cross. You get half of you dry.",
            "mild_failure": "The sun sees you coming and leaves.",
            "failure": "Both sides are now wet and you're blamed.",
            "critical_failure": "The people opposite check your address and send you back, with force and a water pistol.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
        {
            "label": "Boast about your rain barrel",
            "key": "gloat_about_your_water_butt",
            "description": "You've got free water.",
            "critical_success": "By teatime you're selling it back to them at a tidy profit.",
            "success": "You sound so pleased with yourself that they come over to admire the barrel.",
            "mild_success": "They're slightly interested.",
            "mild_failure": "They have a paddling pool and do not care.",
            "failure": "Your rain barrel overflows into your own hallway.",
            "critical_failure": "The barrel bursts, takes the fence with it, and that's the end of your boasting.",
            "checks": {
                "social": 1,
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+S",
                "money": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "money_lost": {"failure": "-S", "critical_failure": -150},
            "sets": {
                "flags": ["mood_smug"],
            },
        },
        {
            "label": "Dance in it",
            "description": "Enjoy it.",
            "critical_success": "Your dance is so joyous that the sunny side climbs over to join in. You're carried about.",
            "success": "You have the time of your life and feel ten years younger.",
            "mild_success": "A short, wet dance.",
            "mild_failure": "You catch a chill while spinning round.",
            "failure": "You go over on a drain cover.",
            "critical_failure": "Somebody on the sunny side films it, with their own soundtrack.",
            "checks": {
                "health": 1,
                "happiness": 1,
            },
            "effects": {
                "happiness": "+L",
                "fitness": "+S",
            },
            "failure_effects": {
                "health": "-S",
                "social": "-S",
            },
            "failure_sets": {
                "flags": ["mood_soggy"],
            },
        },
        {
            "label": "Hold a reception in the rain",
            "key": "member_rain_reception",
            "description": "Your guests like it this way.",
            "conditions": {"flags": ["member_frogs"]},
            "critical_success": "The best party the Pond has ever been to. The sunny side crosses over and begs to join.",
            "success": "Forty frogs, a tray of nibbles and not one complaint about the weather.",
            "mild_success": "A small, damp, successful gathering.",
            "mild_failure": "The guests stay on after you've gone blue.",
            "failure": "The rain stops the moment they arrive, and they blame the host.",
            "critical_failure": "The guests move indoors. All of them. Into your bed.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M", "money": "-XS"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
