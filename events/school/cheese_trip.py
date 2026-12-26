# The School Trip to the Cheese Factory

EVENT = {
    "id": "school_cheese_trip",
    "stages": ["teen"],
    "title": "The School Trip to the Cheese Factory",
    "description": (
        "The Year 11 trip is to a cheese factory in a damp valley. The guide "
        "is a man called Clive who talks about curds the way other people "
        "talk about the moon landings.\n\n"
        "There is a viewing platform over the great vat. There is a sign "
        "that says 'DO NOT LEAN'. The railing is quite low."
    ),
    "options": [
        {
            "label": "Lean over for a better look",
            "description": "The sign is more of a suggestion.",
            "critical_success": "You spot a tiny diamond ring in the curds. Clive is so grateful he names a new cheese after you.",
            "success": "An incredible view of the curds. You understand Clive now. You really do.",
            "mild_success": "You see the vat, and the vat sees you. It's oddly moving.",
            "mild_failure": "Your phone falls in. It's part of a cheddar now. It will be sold in Leeds.",
            "failure": "You slip and end up waist-deep in warm whey. The coach home is very quiet.",
            "critical_failure": "You lean too far. The vat welcomes you. You become a very small part of a very large cheese.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "intelligence": "+S"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Fell into the vat on a school trip to the cheese factory",
            "money_lost": {"mild_failure": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "school_mystery_meat",
                                "option": "eat_it_anyway",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Having survived the Tuesday pie, you fear no vat. An incredible view of the curds. You understand Clive now.",
                    "mild_success": "You lean out, your stomach remembers the pie, and you lean back again, having seen enough.",
                    "failure": "The pie in you shifts to the left. You follow it into the warm whey. The coach home is very quiet.",
                }
            ],
        },
        {
            "label": "Ask Clive lots of questions",
            "description": "Make his day.",
            "critical_success": "Clive weeps with joy and gives you a lifetime supply of cheese. Your fridge will never recover.",
            "success": "Clive answers every question with great passion. You learn more about cheese than any person should.",
            "mild_success": "Clive's answer to your first question lasts the whole trip. You learn a lot about one cheese.",
            "mild_failure": "You ask a question about margarine. Clive goes very quiet and has to sit down.",
            "failure": "Your classmates are furious: your questions make the tour two hours longer.",
            "critical_failure": "Clive adopts you as his apprentice. He keeps writing. The letters are long and all about rennet.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Raid the free samples",
            "description": "They're free. That's what free means.",
            "critical_success": "You eat every sample and feel incredible. You've developed a cheese immunity. You fear nothing.",
            "success": "A beautiful hour of free cheese. You sleep the whole way home, smiling.",
            "mild_success": "Lovely cheese, then terrible dreams about cheese.",
            "mild_failure": "You eat a blue one that Clive warns was 'not for beginners'. The coach stops three times.",
            "failure": "You are banned from the factory, the valley and possibly dairy.",
            "critical_failure": "You eat the display cheese, which was made of wax in 1962. Clive calls an ambulance.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Sit at the back of the coach",
            "description": "Skip the tour. Sit with your friends.",
            "critical_success": "You spend the day laughing at the back of the coach. It turns out to be the best day of the school year.",
            "success": "A good day of gossip and crisps. You hear the cheese was a bit dull anyway.",
            "mild_success": "It's nice, but the coach driver plays the same song nine times.",
            "mild_failure": "The coach is locked. You sit on the grass in the drizzle for four hours.",
            "failure": "A teacher finds you and makes you write an essay on cheese.",
            "critical_failure": "The coach leaves without you. You get home by milk lorry, very late, smelling like a farm.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
