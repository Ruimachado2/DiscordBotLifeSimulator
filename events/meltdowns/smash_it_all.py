# A meltdown at home: things get broken.

EVENT = {
    "id": "meltdown_smash_it_all",
    "title": "Everything Is Annoying",
    "description": (
        "MELTDOWN. The toast landed butter-side down. Then the other slice did. Then "
        "you stubbed your toe on the thing you stubbed it on yesterday.\n\n"
        "You are standing in the middle of the room, breathing very loudly, looking "
        "at your belongings. Your belongings are looking back."
    ),
    "meltdown": True,
    "no_tokens": True,
    "options": [
        {
            "label": "Throw the gaming PC out of the window",
            "description": "It knows what it did.",
            "critical_success": "The PC sails out of the window in a perfect arc and lands in a skip. It's the most satisfying thing you've ever seen. You feel lighter. And poorer.",
            "success": "Out it goes. You watch it hit the lawn and feel the stress drain away with it. Then you remember how much it cost.",
            "mild_success": "You throw it. It's heavier than you thought and only gets as far as the windowsill. You push it the rest of the way.",
            "mild_failure": "You throw it, regret it mid-air and run downstairs to catch it. You don't catch it.",
            "failure": "The PC goes out of the window and through the neighbour's greenhouse. You pay for both.",
            "critical_failure": "The PC goes out of the window and lands on your own car. Both are destroyed. A passing child applauds.",
            "conditions": {"flags": ["item_gaming_pc"]},
            "checks": {"stress": -1},
            "effects": {"stress": "-XL"},
            "failure_effects": {"money": "-M", "happiness": "-M"},
            "sets": {"flags": ["-item_gaming_pc"]},
            "failure_sets": {"flags": ["-item_gaming_pc"]},
        },
        {
            "label": "Smash plates in the garden",
            "description": "Old plates. Mostly old plates.",
            "critical_success": "You smash every chipped plate you own against the garden wall. It's wonderful. The neighbours come out and join in with theirs.",
            "success": "Plate after plate after plate. By the end you're laughing. You sweep up and make a cup of tea in your one remaining mug.",
            "mild_success": "It helps. You only realise afterwards that one of them was the nice plate from your gran.",
            "mild_failure": "The plates won't break. They bounce. It makes you angrier.",
            "failure": "A bit of plate bounces back and catches your shin. You smash the rest out of spite, while limping.",
            "critical_failure": "You smash a plate and the wall falls down. It was load-bearing. It was holding up the shed.",
            "checks": {"health": 1},
            "effects": {"stress": "-L", "money": "-XS"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
        {
            "label": "Clean the whole house, angrily",
            "description": "Furious hoovering.",
            "critical_success": "You clean so hard the house sparkles. You find £20, the TV remote and your sense of calm, all under the sofa.",
            "success": "Three hours of furious hoovering later, the house is spotless and so is your mood.",
            "mild_success": "The house is cleaner and you're calmer, but the hoover has eaten a sock and won't give it back.",
            "mild_failure": "You start cleaning, get distracted by an old photo album and end up crying on the stairs.",
            "failure": "You hoover up an important letter, a sock and a hamster's worth of fluff. The hoover dies. So does your calm.",
            "critical_failure": "You hoover so angrily the hoover explodes in a cloud of dust. The house is dirtier than when you started.",
            "checks": {"stress": -1, "health": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-L", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "in_strange_mood",
                        ],
                    },
                    "success": "You clean for three hours and put every interesting bit of fluff to one side, for the work. You feel much better.",
                    "mild_success": "The house gets half clean. The other half is now 'materials'.",
                    "failure": "You hoover up the drawings. All of them. The noise you make frightens the hoover.",
                },
            ],
        },
        {
            "label": "Book a rage room",
            "description": "Pay to smash someone else's things.",
            "critical_success": "You smash a printer, a television and a vase shaped like a duck. The staff give you a certificate. You feel reborn.",
            "success": "Goggles on, bat in hand, fifteen minutes of glorious destruction. You float out of there.",
            "mild_success": "It's fun, but you're so polite you apologise to every plate before smashing it.",
            "mild_failure": "You swing too hard and hit the light. The session ends early in the dark.",
            "failure": "You enjoy it so much you get banned for 'excessive enthusiasm'. Your money is not refunded.",
            "critical_failure": "You smash the safety glass by mistake. The rage room is now raging at you.",
            "conditions": {"money": {"min": 15}},
            "checks": {"health": 1},
            "effects": {"stress": "-XL", "money": "-S"},
            "failure_effects": {"stress": "+S", "money": "-S"},
        },
        {
            "label": "Lie on the floor until it passes",
            "description": "The floor is cool and asks for nothing.",
            "critical_success": "You lie on the floor and the cat lies on you. After an hour you both get up and everything is somehow fine.",
            "success": "You lie on the floor and breathe. Slowly, the room stops being annoying.",
            "mild_success": "It helps, until the postman sees you through the letterbox and asks if you're all right.",
            "mild_failure": "You lie on the floor and find the thing you stubbed your toe on. It's a Lego brick. You lie on that too.",
            "failure": "You lie down and immediately remember everything that's wrong with your life, in order.",
            "critical_failure": "You lie on the floor so long the neighbour calls an ambulance. The paramedics are lovely, but you're mortified.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
    ],
}
