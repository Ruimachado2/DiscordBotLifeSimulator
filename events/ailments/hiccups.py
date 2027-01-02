# The Hiccups

EVENT = {
    "id": "ail_hiccups",
    "title": "The Hiccups",
    "description": "You have had the hiccups for three hours. They are loud, regular and timed to arrive on the most important word of every sentence.",
    "options": [
        {
            "label": "Drink from the wrong side of the glass",
            "description": "An old trick.",
            "critical_success": "They stop at once and you find you've developed a lovely party trick.",
            "success": "One careful sip and they're gone.",
            "mild_success": "They slow to one every few minutes.",
            "mild_failure": "You pour the water up your nose.",
            "failure": "You pour the lot down your front and hiccup on.",
            "critical_failure": "You inhale the glass of water and need thumping hard.",
            "effects": {
                "stress": "-S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": 15,
                "health": "-XS",
            },
        },
        {
            "label": "Ask someone to scare you",
            "description": "Make it a good one.",
            "critical_success": "The fright is magnificent, the hiccups flee and you both laugh all evening.",
            "success": "Boo! Gone.",
            "mild_success": "The fright takes half of them away.",
            "mild_failure": "They say 'boo' very politely.",
            "failure": "They wait until you're holding soup.",
            "critical_failure": "The scare is so good you leap into a door frame.",
            "effects": {
                "social": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Hold your breath for a full minute",
            "description": "Purple is normal.",
            "critical_success": "Cured, and your lungs are the better for it.",
            "success": "You make it and the hiccups don't.",
            "mild_success": "You make forty seconds, which helps a bit.",
            "mild_failure": "You hiccup with your mouth shut, painfully.",
            "failure": "You go dizzy and have to lie on the floor.",
            "critical_failure": "You faint into the laundry basket.",
            "effects": {
                "health": "+S",
                "fitness": "+XS",
            },
            "failure_effects": {
                "health": -15,
            },
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
        },
        {
            "label": "Carry on as normal",
            "description": "Own it.",
            "critical_success": "Your hiccups fall into a rhythm that a passing busker pays you to keep up.",
            "success": "People find it charming, and the hiccups stop by teatime.",
            "mild_success": "They're gone by bedtime.",
            "mild_failure": "You hiccup through a whole telephone call.",
            "failure": "You hiccup all night and get no sleep.",
            "critical_failure": "You hiccup again and again while everyone is quiet to remember someone.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
                "social": "-XS",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
        },
    ],
}
