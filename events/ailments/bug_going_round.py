# A bug is doing the rounds

EVENT = {
    "id": "ail_bug_going_round",
    "title": "Something Going Round",
    "weight": 3,
    "description": "Everyone in town is sneezing in the same key. You woke up with a throat like a doormat and a head full of porridge.",
    "options": [
        {
            "label": "Soldier on as normal",
            "description": "It's only a sniffle.",
            "critical_success": "You march through the day so briskly that the bug gives up and leaves. You've never felt better.",
            "success": "You get through everything on your list and the sniffle fades by teatime.",
            "mild_success": "You manage, mostly, though you sneeze on a very patient duck.",
            "mild_failure": "By lunch you're shivering on a bench and wishing you'd stayed in.",
            "failure": "You collapse in the bread aisle and spend the week in bed with a fever.",
            "critical_failure_effects": {"health": -35},
            "critical_failure": "It goes to your chest. You're properly, frighteningly ill, and it takes a long time to shift.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": -30, "stress": 20},
        },
        {
            "label": "Stay under the duvet",
            "description": "Soup, sleep and nobody's business.",
            "critical_success": "You sleep for eighteen hours and wake up new.",
            "success": "A day of soup and dozing sorts you out.",
            "mild_success": "You feel a bit better, and very crumpled.",
            "mild_failure": "You lie there feeling rotten and counting everything you aren't doing.",
            "failure": "The duvet doesn't help. The cough settles in for a long stay.",
            "critical_failure": "You doze off with the window open in the sleet and wake up far worse.",
            "checks": {"happiness": 1},
            "effects": {"health": "+S", "social": "-XS"},
            "failure_effects": {"health": -25, "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_vendor_mug",
                                "option": "fill_it_up_again",
                                "outcome": "win",
                            }
                        ],
                        "cast": {"vendor": "met"},
                    },
                    "success": "The van stops outside. {vendor} hasn't forgotten the second mug, and hands something cold and lemony through your window. By teatime you're on the mend.",
                    "failure": "{vendor} hears you're poorly and kindly leaves a tub on the step. You can't face going to get it, and lie there listening to it melt.",
                }
            ],
        },
        {
            "label": "Try Nan's onion remedy",
            "description": "Onions in your socks. She swears by it.",
            "critical_success": "Against all science, you're cured by breakfast. You smell dreadful and feel superb.",
            "success": "Whether it's the onions or the time, you shake it off.",
            "mild_success": "You're no worse, and nobody comes near enough to give you anything else.",
            "mild_failure": "It doesn't work and now your socks are ruined.",
            "failure": "The bug likes onions. It invites a friend.",
            "critical_failure": "You slip on an onion in the night and land hard, still full of cold.",
            "checks": {"intelligence": 1},
            "effects": {"health": "+S", "happiness": "+XS"},
            "failure_effects": {"health": -25, "social": "-S"},
        },
    ],
}
