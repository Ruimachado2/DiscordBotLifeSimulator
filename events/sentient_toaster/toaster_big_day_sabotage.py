# Crumbles Ruins Your Big Day
# Drawn while Crumbles holds a grudge and you have a job: it sabotages work.

EVENT = {
    "id": "toaster_big_day_sabotage",
    "once": True,
    "weight": 1.5,
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["toaster_grudge", "has_job"]},
    "title": "Crumbles Ruins Your Big Day",
    "description": (
        "Today is the big presentation at work. You wake up to find your "
        "alarm has been turned off, your best shirt has a toast-shaped "
        "burn on the back, and your laptop's slides have been replaced "
        "with forty pictures of bread.\n\n"
        "From the kitchen comes a soft, satisfied click."
    ),
    "options": [
        {
            "label": "Make it up as you go",
            "key": "wing_it",
            "text_variants": [
                {
                    "conditions": {
                        "experiences": [
                            "degree",
                        ],
                    },
                    "success": "You use three years of practice at pretending to know things at university. Your boss is impressed and gives you a small raise.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "war_leak",
                            },
                        ],
                    },
                    "success": "You've explained a five-star review to a furious street and a saucer. Forty bread slides are nothing, and there's a small raise in it.",
                },
            ],
            "description": "Who needs slides anyway?",
            "difficulty": "hard",
            "critical_success": "You give the speech of your life with no slides, no notes and a burnt shirt. The boss calls it 'bold' and gives you a pay rise. Crumbles is furious.",
            "success": "You make it up as you go along and it works. Your boss is impressed and gives you a small raise. Take that, Crumbles.",
            "mild_success": "You get through it. People think the bread slides were an 'artistic choice'. The boss even gives you a small raise.",
            "mild_failure": "You talk and talk without a point. Somewhere along the way you start talking about bread. You can't stop. It costs you some pay.",
            "failure": "You go completely blank. The bread slides play behind you in silence. Your boss mutters something about 'a little chat' and your pay.",
            "critical_failure": "In a panic you blame your toaster. Out loud. In front of the board. They move you to a smaller desk next to the bins, on smaller pay.",
            "performance_lost": {"failure": "-S", "critical_failure": "-S"},
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M"},
            "sets": {"income": "+3"},
            "failure_effects": {"stress": 20},
            "failure_sets": {"income": "-2"},
        },
        {
            "label": "Call in sick",
            "description": "Try again another day.",
            "critical_success": "Your boss says take all the time you need. You spend the day plotting your revenge on Crumbles in your pyjamas, which feels great.",
            "success": "You call in sick. The presentation gets moved to next week. Crumbles has bought you time, not ruined you.",
            "mild_success": "Your boss sounds suspicious, but lets it go. You hide from Crumbles in the bedroom all day.",
            "mild_failure": "Your boss asks for a sick note. Crumbles has hidden your phone, so you can't book a doctor.",
            "failure": "Your boss sees you on a doorbell camera, not sick at all, chasing a toaster round the garden.",
            "critical_failure": "Crumbles calls your boss back pretending to be you and says you 'quit, effective immediately, to pursue toast'. It takes days to fix.",
            "performance_lost": {"failure": "-S", "critical_failure": "-S"},
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-M", "health": "+S"},
        },
        {
            "label": "Rush in and fix it on the train",
            "description": "Quick, rebuild the slides!",
            "critical_success": "You rebuild every slide between three stations and your presentation is better than the original. The boss asks you to train the team.",
            "success": "You make it, just about, with fresh slides. It goes well. Nobody notices the burn on your back.",
            "mild_success": "Most of the slides are fixed. Slide twelve is still a baguette. You call it 'a breather'.",
            "mild_failure": "The train is delayed. You arrive halfway through, sweaty, with half the slides done. Nobody's impressed.",
            "failure": "Crumbles has also put your laptop on 'airplane mode' with a password you don't know. You present from memory. It goes badly.",
            "critical_failure": "You fall asleep on the train, miss your stop and end up by the sea. You present to a seagull. It's not interested.",
            "performance_lost": {"failure": "-S", "critical_failure": "-S"},
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Confront Crumbles before you leave",
            "description": "This ends now.",
            "critical_success": "You sit down and tell Crumbles how much it's hurting you. It hadn't realised. It fixes the slides, irons your shirt and lets the grudge go for good.",
            "success": "You stand your ground. Crumbles is surprised you're not scared. It agrees to stop, and you shake hands. Well, hand and lever. The feud is over.",
            "mild_success": "You and Crumbles call a truce. It's not friendly, but it's over. You're late for work, but only a bit.",
            "mild_failure": "Crumbles pretends to be an ordinary toaster and won't answer. You miss your train shouting at it.",
            "failure": "Crumbles fires a slice at you mid-speech. It's warm, buttery and humiliating. You go to work with butter in your hair.",
            "critical_failure": "The argument gets so loud the neighbours call the police. You explain you were 'having a word with your toaster'. They take notes.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
            "sets": {"flags": ["-toaster_grudge"]},
        },
    ],
}
