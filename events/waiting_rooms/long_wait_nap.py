# Gone Over the Hour

EVENT = {
    "id": "wait_long_wait_nap",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Gone Over the Hour",
    "description": "The radiator is warm, the clock is slow and the chair has moulded to your shape. Your eyelids have made a decision.",
    "options": [
        {
            "label": "Have a proper nap",
            "description": "Just rest them.",
            "critical_success": "You wake refreshed, cured of whatever it was and first in line.",
            "success": "A lovely nap. The nurse wakes you gently for your turn.",
            "mild_success": "A decent nap, with a crease across your face for the appointment.",
            "mild_failure": "You wake shouting about custard.",
            "failure": "You sleep through your name three times.",
            "critical_failure": "You wake in the dark with a blanket, a label and no way out until morning.",
            "effects": {"health": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Stay awake with exercises",
            "description": "Discreet ones.",
            "critical_success": "Your seated leg lifts inspire a class. The doctor takes your blood pressure and gasps with joy.",
            "success": "You stay alert and your blood gets moving.",
            "mild_success": "You stay awake, mostly out of embarrassment.",
            "mild_failure": "You get cramp.",
            "failure": "You kick a pensioner's shopping.",
            "critical_failure": "You pull something, which at least gives the doctor something to look at.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M"},
            "failure_effects": {"health": "-S"},
            "money_lost": {"failure": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wait_long_wait_nap",
                                "option": "have_a_proper_nap",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "success": "Having slept through your name before, you take no chances. Your blood is very much moving.",
                    "failure": "You're so determined not to nod off this time that you give yourself cramp.",
                },
            ],
        },
        {
            "label": "Daydream about revenge",
            "description": "Against the clock specifically.",
            "critical_success": "You imagine it so vividly that the clock speeds up out of fright.",
            "success": "A satisfying little fantasy. Time passes.",
            "mild_success": "It passes some time, but not enough.",
            "mild_failure": "You mutter out loud and lose a neighbouring seat.",
            "failure": "You're still plotting when you go in, and it shows.",
            "critical_failure": "You shake your fist at the clock just as it falls off the wall. Everyone thinks it was you.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "difficulty": "easy",
        },
        {
            "label": "Wait in your car",
            "description": "Your own seat, your own radio.",
            "critical_success": "They send someone out to fetch you, with a cup of tea and an apology.",
            "success": "A comfy wait and a good song. You stroll in right on time.",
            "mild_success": "Comfy, but you nearly miss your turn.",
            "mild_failure": "The receptionist can't find you and moves on.",
            "failure": "You flatten the battery with the radio.",
            "critical_failure": "You doze off and wake with a parking ticket and no appointment.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
            "conditions": {"flags": ["item_car"], "experiences": ["driving"]},
        },
    ],
}
