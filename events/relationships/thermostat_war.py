# The Great Thermostat War

EVENT = {
    "id": "rel_thermostat_war",
    "conditions": {
        "partner": ["dating", "married"],
        "living": ["shared", "own_place"],
        "stress": {"min": 30},
    },
    "weight": 1.5,
    "title": "The Great Thermostat War",
    "description": (
        "It started small. You turned the heating down a degree. "
        "{partner} turned it up two. Now it's been three weeks.\n\n"
        "The thermostat has a padlock on it. There are notes. One of you "
        "is wearing a ski suit indoors. The other one is wearing shorts "
        "out of spite."
    ),
    "options": [
        {
            "label": "Couples counselling",
            "description": "A professional. And a neutral room temperature.",
            "critical_success": "The counsellor sorts it in one session and installs a smart thermostat that agrees with you both. You leave holding hands at 20.5 degrees.",
            "success": "The counsellor helps you see it was never about the thermostat. You leave holding hands, at 20 degrees exactly.",
            "mild_success": "You agree on 21 degrees in the counselling room. At home it's 21 degrees plus an extra blanket for one of you. Close enough.",
            "mild_failure": "The counsellor helps a bit, but the room is freezing. You both spend the session glaring at the radiator instead of each other.",
            "failure": "The counsellor takes {partner}'s side. And then your side. You end up fighting about the counsellor.",
            "critical_failure": "The counsellor reveals their own thermostat war at home and cries for the whole hour. You pay them, then comfort them.",
            "checks": {"social": 1, "stress": -1},
            "difficulty": "easy",
            "effects": {"money": "-S", "stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Make a spreadsheet of grievances",
            "description": "Columns. Colour coding. Evidence.",
            "critical_success": "The spreadsheet is so beautiful that {partner} laughs, adds a pie chart, and you sign a ceasefire. You frame both.",
            "success": "The spreadsheet is so thorough you both start laughing. You frame it. The war is over.",
            "mild_success": "The spreadsheet ends the war, but {partner} insists on a weekly review meeting. It has minutes. Someone has to take the minutes.",
            "mild_failure": "{partner} finds a formula error in your spreadsheet. The war isn't over, but it has moved to email.",
            "failure": "They make a counter-spreadsheet with charts. It's better than yours. Things get worse.",
            "critical_failure": "{partner} replies with a forty-page report and a laminated chart. Your spreadsheet crashes the computer, and somehow the boiler.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Storm out dramatically",
            "description": "Slam the door. Mean it.",
            "critical_success": "You walk off your rage and come back with chips, flowers and a portable heater. All is forgiven, twice.",
            "success": "You walk around the block, cool down (literally) and come home with chips. All is forgiven.",
            "mild_success": "You calm down and come back with chips. All is forgiven, but you forgot the vinegar, and that is now a small new war.",
            "mild_failure": "You come back an hour later and they've packed your things very neatly. It's over, but at least everything is folded.",
            "failure": "You storm out so dramatically that they put your slippers on the doorstep. It's over.",
            "critical_failure": "You slam the door so hard the thermostat falls off the wall. {partner} keeps it, the padlock and the good duvet. It's over.",
            "text_variants": [
                {
                    "conditions": {"cast": {"neighbour": "met"}},
                    "success": "You storm as far as {neighbour}'s kitchen, where the heating is lovely. You come home with a casserole and all is forgiven.",
                    "mild_failure": "{neighbour} finds you on the pavement in your ski jacket and asks questions until you'd rather be cold at home.",
                    "failure": "You storm out so dramatically that they change the locks. {neighbour} watches it all with a mug. It's over.",
                }
            ],
            "checks": {"stress": -1, "social": 1},
            "difficulty": "hard",
            "effects": {"stress": "-L"},
            "failure_effects": {"happiness": "-L", "stress": "+M"},
            "failure_sets": {"partner": "single"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Apologise with interpretive dance",
            "description": "Words aren't enough. Movement is.",
            "critical_success": "Your dance is so moving that {partner} joins in. You perform it as a duet called 'Twenty-One Degrees' at the local talent show.",
            "success": "Your dance about 'warmth and compromise' is so heartfelt, and so bad, that they forgive you instantly.",
            "mild_success": "They forgive you, mainly so you'll stop. The war ends. The dance is never spoken of again.",
            "mild_failure": "They don't understand the dance, but they understand the effort. The war continues at a slightly lower temperature.",
            "failure": "They think the dance is mocking them. It was meant to be a snowflake. It looked like a rude gesture.",
            "critical_failure": "Mid-twirl, you kick the thermostat and it jumps to 30 degrees. {partner} thinks that was the plan all along.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
    ],
}
