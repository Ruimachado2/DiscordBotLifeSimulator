# The Duck Crossing Guard

EVENT = {
    "id": "job_duck_crossing_guard",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Duck Crossing Guard",
    "description": (
        "You have been hired by the village green committee to stop traffic so ducks can cross the road to the pond. You have a bright yellow vest, a stop sign on a stick and a whistle that nobody has explained.\n\nToday, eleven ducklings are queuing at the kerb. A bus is approaching."
    ),
    "options": [
        {
            "label": "Hold up the sign and stand firm",
            "description": "Duty calls.",
            "critical_success": "The bus stops, the ducks cross in a perfect line and the passengers applaud. The driver gives you a salute.",
            "success": "The traffic halts and the ducks waddle over. A passing child waves to you like a hero.",
            "mild_success": "The traffic stops, but one duckling takes a very long time. You hear a lot of hooting.",
            "mild_failure": "The bus stops an inch from you. The ducks stop to stare at it.",
            "failure": "A car ignores the sign, and you have to jump out of the way. The ducks are fine, you are not.",
            "critical_failure": "You stand firm. The number 7 does not. The ducks cross safely over what's left of your whistle, and each one bows its head.",
            "checks": {"social": 1, "health": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "deadly": "Stood firm with a lollipop sign in front of the number 7 bus",
        },
        {
            "label": "Quack at the ducks",
            "description": "Speak their language.",
            "critical_success": "The ducks understand perfectly and march across in formation. A local news crew films it and you get a bonus.",
            "success": "Your quack is convincing and the ducks cross in a tidy line.",
            "mild_success": "A few ducks cross. The others look at you with pity.",
            "mild_failure": "The ducks ignore you, but an old man gives you a thumbs-up.",
            "failure": "One duck quacks back in what you believe is an insult.",
            "critical_failure": "A passing driver films your quacking and posts it. You become 'the duck man' for the week.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "-S"},
            "money_gained": {"critical_success": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "college_cursed_dissertation",
                            },
                        ],
                    },
                    "success": "You learned a lot of Duck from Professor Waddle's chapters. The ducklings cross in formation and one asks for an autograph.",
                    "mild_success": "The Duck you learned for your studies is a bit too formal, but they get across.",
                    "failure": "You quote Professor Waddle. These ducks don't agree with him at all.",
                },
            ],
        },
        {
            "label": "Carry the ducklings across yourself",
            "description": "Faster, surely.",
            "critical_success": "You carry all eleven across in two trips. The mother duck bows her head and the village gives you a small cake.",
            "success": "You get them all across with only a few pecks. The committee is impressed.",
            "mild_success": "You lose one on the way and find it in your pocket later.",
            "mild_failure": "The ducklings wriggle free and run in every direction. You get most of them back.",
            "failure": "The mother duck attacks your ankles. You limp for a week.",
            "critical_failure": "The mother duck chases you down the high street, with ducklings in tow. A photographer gets it all.",
            "checks": {"fitness": 1},
            "effects": {"stress": "+S", "money": "+XS"},
        },
        {
            "label": "Write a strongly worded sign",
            "description": "Change how people behave.",
            "critical_success": "Your sign, 'SLOW DOWN: YOU ARE A GUEST HERE', becomes a village landmark. Drivers slow for it out of shame.",
            "success": "The sign works. Cars slow down and a few drivers even wave.",
            "mild_success": "The sign is read by two people and a dog. It is a start.",
            "mild_failure": "The sign is misspelled and says 'DUCKS CROSING: PLEASE STOP OR ELSE'. It sounds like a threat.",
            "failure": "The committee asks you to take it down because it sounds rude.",
            "critical_failure": "Someone adds a rude word to your sign overnight and the committee blames you for it.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-XS", "happiness": "+S"},
        },
    ],
}
