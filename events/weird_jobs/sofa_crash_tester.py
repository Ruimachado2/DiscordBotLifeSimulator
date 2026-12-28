# Sofa Crash Tester

EVENT = {
    "id": "job_sofa_crash_tester",
    "stages": ["young_adult", "adult"],
    "title": "Sofa Crash Tester",
    "description": (
        "Plumpington Furnishings has hired you as a crash-test human. Your job is to fall "
        "on sofas from great heights to prove how soft they are. The safety briefing is "
        "a man called Clive saying 'should be fine'.\n\n"
        "Today's tests include a recliner, a beanbag the size of a car and the new "
        "'Sofa Cannon 2'."
    ),
    "options": [
        {
            "label": "The gentle flop test",
            "description": "Fall backwards onto a three-seater.",
            "critical_success": "Your flop is so graceful it's used in the advert. Your face is on every bus in the country, looking blissful.",
            "success": "A perfect flop. The sofa passes with flying colours and so do you.",
            "mild_success": "Good flop, but you land on the TV remote. The test is ruled 'a bit lumpy'.",
            "mild_failure": "You miss the sofa slightly and land on the arm. It's harder than it looks.",
            "failure": "The sofa folds up with you inside it. You're fished out by Clive with a broom.",
            "critical_failure": "The sofa is a sofa bed. It unfolds with you on it and launches you into the canteen.",
            "checks": {"health": 1},
            "difficulty": "easy",
            "effects": {"money": "+S", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {"injuries": {"min": 1}},
                    "success": "You have been hurt enough to know how to fall. You land round the sore bits, and the sofa passes.",
                    "failure": "You flop straight onto the bad bit. Clive fishes you out with a broom and asks if it was like that before.",
                }
            ],
        },
        {
            "label": "Write the comfort report",
            "description": "Somebody has to rate the cushions.",
            "critical_success": "Your report is so poetic that Plumpington prints it on every sofa label. You get a bonus and a footstool.",
            "success": "Clear, honest, useful. Clive gives you a thumbs up. It's his highest honour.",
            "mild_success": "Your report is good, but you rate one sofa 'like sitting on a cloud full of crisps', which Marketing don't like.",
            "mild_failure": "You fall asleep testing the recliner. The report just says 'zzz'.",
            "failure": "You accidentally rate the boss's favourite sofa 'one star, would not sit'. He reads it.",
            "critical_failure": "Your report gets the whole range recalled. Plumpington loses millions and Clive his parking space.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "money": "+S", "stress": "-S"},
        },
        {
            "label": "Dive onto the giant beanbag",
            "description": "From the top of the stockroom shelves.",
            "critical_success": "You hit the beanbag dead centre and sink in like a happy pebble. Clive calls it 'beautiful'. It's the first time he's smiled.",
            "success": "Whumpf. Perfect. You emerge grinning with beans in your hair. The beanbag passes.",
            "mild_success": "You hit the beanbag and it bursts. You're fine, but the stockroom is ankle-deep in beans.",
            "mild_failure": "You bounce off the beanbag into a stack of cushions, then a stack of lamps.",
            "failure": "You miss the beanbag entirely and hit the floor next to it. The beanbag is fine.",
            "critical_failure": "The beanbag swallows you. It takes Clive and two security guards an hour to find you.",
            "checks": {"health": 1, "happiness": 1},
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Volunteer for the Sofa Cannon",
            "description": "It fires you at a sofa. The sofa is quite far away.",
            "critical_success": "You fly across the warehouse and land perfectly on the sofa. Plumpington double your pay and name the cannon after you.",
            "success": "You soar through the air and land on the sofa with a thump. Clive applauds. You get a raise.",
            "mild_success": "You hit the sofa, bounce off and land on a second sofa. Two sofas pass. Clive is pleased, and you're put on the payroll.",
            "mild_failure": "You overshoot the sofa and land in the bathroom showroom, in a bath.",
            "failure": "The cannon fires early. You hit the warehouse wall, then a fridge-freezer, then the floor.",
            "critical_failure": "Clive forgot to put the sofa out. He realises at the same moment you do.",
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"money": "+L", "happiness": "+M"},
            "sets": {"flags": ["has_job"], "income": "+3"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Fired from a cannon at a sofa that wasn't there",
        },
    ],
}
