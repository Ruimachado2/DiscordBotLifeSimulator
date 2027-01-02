# The Freshers' Fair

EVENT = {
    "id": "college_freshers_fair",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The Freshers' Fair",
    "description": (
        "The freshers' fair (the clubs fair for new students) is a sports hall full of stalls and people with clipboards who really want you to join. There's the Cheese Appreciation Society, the Napping Club and, right at the back, the Extreme Ironing Society, who iron shirts in dangerous places.\n\nEvery stall wants your email address. One of them wants your soul."
    ),
    "options": [
        {
            "label": "Join the Extreme Ironing Society",
            "description": "First outing: a cliff face.",
            "critical_success": "You iron a perfect shirt halfway up the cliff. It makes the national news. You are the society's president by Wednesday.",
            "success": "A crisp shirt and a breathtaking view. You've found your people.",
            "mild_success": "You iron half a sleeve before the wind takes the board. Still counts.",
            "mild_failure": "You burn your hand on the iron and drop it on a passing sheep.",
            "failure": "The ironing board folds up with you on it and slides a long way down the cliff.",
            "critical_failure": "Halfway up the cliff, the iron is fine, the shirt is fine, but the rope breaks.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+L", "fitness": "+S"},
            "failure_effects": {"health": -30},
            "deadly": "Ironed a shirt halfway up a cliff",
            "critical_success_sets": {"flags": ["mood_viral"]},
        },
        {
            "label": "Join the Competitive Napping Club",
            "description": "Training starts at noon. And ends at noon too.",
            "critical_success": "You nap so beautifully that you win the national championship and feel more rested than ever.",
            "success": "Great naps, lovely people, and you're really very good at it.",
            "mild_success": "You fall asleep, but only come third. The winner snores like a singer.",
            "mild_failure": "You can't get to sleep under pressure. You're dropped from the first team.",
            "failure": "You oversleep and miss your first three lectures.",
            "critical_failure": "You nap through the whole first term. You wake up in January, in the library, with a beard of dust.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "health": "+S"},
            "failure_effects": {"intelligence": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rebel_sleepover_dare",
                                "option": "fall_asleep_suddenly",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You fall asleep at the try-out as well as you pretended to, to escape that sleepover dare. The captain takes you at once.",
                    "mild_success": "A good try-out nap. You were better when you were hiding from a dare.",
                    "failure": "You wake expecting a cup of water on your head, and can't settle all term. Three lectures slip by.",
                }
            ],
        },
        {
            "label": "Sign up for everything",
            "description": "Every stall. Every society. Every leaflet.",
            "critical_success": "You somehow fit it all in. You know everybody on campus and they all like you.",
            "success": "A busy, brilliant term. You make loads of friends.",
            "mild_success": "You go to the first meeting of each and stay in about four.",
            "mild_failure": "Your inbox has eleven thousand emails, all with 'IMPORTANT' in the title.",
            "failure": "The fees to join use up your student loan before October ends.",
            "critical_failure": "You join a society by mistake that is really a trick to make money, selling scented candles.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "money": "-S", "stress": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Take the free pizza and leave",
            "conduct": "selfish",
            "description": "That's what you came for, honestly.",
            "critical_success": "Eleven slices from eleven stalls. You eat like a king and join nothing. Perfect day.",
            "success": "A few slices and a free pen. A successful mission.",
            "mild_success": "One slice. It was pineapple. You eat it anyway.",
            "mild_failure": "You take a slice and are signed up for the Rowing Club before you can swallow.",
            "failure": "The pizza is all gone. A clipboard person spots you and won't let you go for an hour.",
            "critical_failure": "You take the last slice from the Rugby Club's stall. They now know your face.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S", "health": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
