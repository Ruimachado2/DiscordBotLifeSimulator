# Top of the Big Wheel

EVENT = {
    "id": "wed_big_wheel_question",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "partner": "dating",
    },
    "weight": 4,
    "title": "Top of the Big Wheel",
    "description": "The big wheel on the pier has stopped with you and {partner} right at the top. The man below says it'll be a while.",
    "options": [
        {
            "label": "Ask them to marry you",
            "description": "There is nowhere for them to go.",
            "critical_success": "They say yes, and the wheel starts again that instant. You're married on the pier a fortnight later with the wheel man as witness.",
            "success": "They say yes. You marry at the registry office before the candyfloss has worn off.",
            "mild_success": "They say yes, mostly to stop you standing up in the carriage. The wedding is small, windy and real.",
            "mild_failure": "They say 'ask me on the ground'. On the ground you lose your nerve.",
            "failure": "They say not yet, and you both look at the sea for forty minutes.",
            "critical_failure": "The ring goes through the gap in the floor. They take this as a sign.",
            "sets": {
                "partner": "married",
            },
            "effects": {
                "happiness": "+XL",
                "stress": "-S",
            },
            "checks": {
                "happiness": 1,
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Ask what they'd like, someday",
            "description": "Find out what they think first.",
            "critical_success": "You plan an entire imaginary life and agree on every bit of it.",
            "success": "A lovely honest chat with a very good view.",
            "mild_success": "A nice chat, cut short by a gull.",
            "mild_failure": "They think you're asking about lunch.",
            "failure": "You end up arguing about where to keep the bins.",
            "critical_failure": "High up in the air, you find that you disagree about everything.",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Climb down and get help",
            "description": "Be a hero.",
            "critical_success": "You climb down like a monkey and get free rides for life.",
            "success": "You reach the ground and pull the right lever.",
            "mild_success": "You get halfway and are talked back.",
            "mild_failure": "You get one leg over and think again.",
            "failure": "You're stuck on a spoke until the fire brigade come.",
            "deadly": "Climbed down a big wheel in wedding shoes",
            "critical_failure": "You drop both shoes on the pier manager, and then, having nothing left to grip with, you drop yourself on him too. He's fine. He was wearing a very good hat.",
            "effects": {
                "fitness": "+S",
                "happiness": "+S",
            },
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
            "failure_effects": {
                "health": -15,
                "stress": 15,
            },
        },
        {
            "label": "Hold hands and wait",
            "description": "It's a good view.",
            "critical_success": "The sun sets just for you. It's one of the best hours of your life.",
            "success": "A very peaceful hour.",
            "mild_success": "Peaceful, if chilly.",
            "mild_failure": "Somebody needs the loo.",
            "failure": "The candyfloss blows away, then {partner}'s hat.",
            "critical_failure": "It rains sideways for two hours and {partner} blames your choice of ride.",
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
