# The Kit Shed

EVENT = {
    "id": "diy_shed_build",
    "stages": ["adult", "senior"],
    "title": "The Kit Shed",
    "description": "A shed kit has been delivered to you by mistake: four hundred pieces, a bag of nails and a cheerful leaflet that says 'Two hours, two people!'.",
    "options": [
        {
            "label": "Build it with your partner",
            "description": "Teamwork.",
            "critical_success": "You build it in ninety minutes and kiss in the doorway. It's the best shed in the county.",
            "success": "A decent shed, and you're still speaking.",
            "mild_success": "The shed's up. You two aren't very friendly right now.",
            "mild_failure": "{partner} holds the wrong end and you stay cross about it.",
            "failure": "The roof comes down and the argument goes on till midnight.",
            "critical_failure": "You build it around yourselves, with no door, and have to be cut out.",
            "conditions": {"partner": ["dating", "married"]},
            "checks": {"social": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Build it alone",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "diy_garage_boot_bench",
                                "option": "carry_it_home",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "It takes all day, but the shed goes up round your great oak workbench.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "diy_garage_boot_bench",
                                "option": "fetch_it_in_your_car",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "It takes all day, but the workbench you drove home finally has a roof over it.",
                },
            ],
            "description": "Two hours, one hero.",
            "critical_success": "You finish it single-handed and it's so fine that someone offers to rent it.",
            "success": "It takes all day, but it's a proper shed.",
            "mild_success": "It's a shed, if you don't look at the back.",
            "mild_failure": "You nail your sleeve to the floor.",
            "failure": "It falls flat in the first breeze.",
            "critical_failure": "The geese move in before the roof is on, and charge you to look inside.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": -15, "stress": 15},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Send it back",
            "description": "Not your shed.",
            "critical_success": "The firm is so astonished by your honesty that they send a reward.",
            "success": "A man collects it and thanks you.",
            "mild_success": "He collects most of it.",
            "mild_failure": "Nobody comes for weeks and you live among planks.",
            "failure": "They insist you ordered it and charge you.",
            "critical_failure": "They deliver a second one.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S"},
        },
    ],
}
