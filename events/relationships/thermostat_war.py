# The Great Thermostat War

EVENT = {
    "id": "rel_thermostat_war",
    "conditions": {"partner": ["dating", "married"], "stress": {"min": 30}},
    "weight": 1.5,
    "title": "The Great Thermostat War",
    "description": (
        "It started small. You turned the heating down a degree. Your "
        "partner turned it up two. Now it's been three weeks.\n\n"
        "The thermostat has a padlock on it. There are notes. One of you "
        "is wearing a ski suit indoors. The other one is wearing shorts "
        "out of spite."
    ),
    "options": [
        {
            "label": "Couples counselling",
            "description": "A professional. And a neutral room temperature.",
            "success": "The counsellor helps you see it was never about the thermostat. You leave holding hands, at 20 degrees exactly.",
            "failure": "The counsellor takes your partner's side. And then your side. You end up fighting about the counsellor.",
            "checks": {"social": 1, "stress": -1},
            "difficulty": "easy",
            "effects": {"money": "-S", "stress": "-M", "happiness": "+S"}
        },
        {
            "label": "Make a spreadsheet of grievances",
            "description": "Columns. Colour coding. Evidence.",
            "success": "The spreadsheet is so thorough you both start laughing. You frame it. The war is over.",
            "failure": "They make a counter-spreadsheet with charts. It's better than yours. Things get worse.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"}
        },
        {
            "label": "Storm out dramatically",
            "description": "Slam the door. Mean it.",
            "success": "You walk around the block, cool down (literally) and come home with chips. All is forgiven.",
            "failure": "You storm out so dramatically that they change the locks. It's over.",
            "checks": {"stress": -1, "social": 1},
            "difficulty": "hard",
            "effects": {"stress": "-L"},
            "failure_effects": {"happiness": "-L", "stress": "+M"},
            "failure_sets": {"partner": "single"}
        },
        {
            "label": "Apologise with interpretive dance",
            "description": "Words aren't enough. Movement is.",
            "success": "Your dance about 'warmth and compromise' is so heartfelt, and so bad, that they forgive you instantly.",
            "failure": "They think the dance is mocking them. It was meant to be a snowflake. It looked like a rude gesture.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S", "social": "-S"}
        }
    ]
}
