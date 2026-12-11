# The Night Shift

EVENT = {
    "id": "vamp_night_shift",
    "forms": ["vampire"],
    "weight": 1.5,
    "title": "The Night Shift",
    "description": (
        "Being immortal is expensive. Capes don't clean themselves. You "
        "need a job, and it has to be at night.\n\n"
        "The job centre has three options for someone with 'unusual "
        "hours and excellent night vision'."
    ),
    "options": [
        {
            "label": "Work at the blood bank",
            "description": "Tempting. Very tempting.",
            "success": "You're the most dedicated employee they've ever had. You know every blood type by smell. Promotion within a month.",
            "failure": "The stock goes down mysteriously every night. You are moved to the gift shop.",
            "checks": {"stress": -1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "+M", "happiness": "+M"},
            "sets": {"income": 14},
            "failure_sets": {"income": 6}
        },
        {
            "label": "Late-night radio host",
            "description": "A spooky voice for a spooky hour.",
            "success": "'Midnight with the Count' becomes a cult hit. Insomniacs across the country adore you.",
            "failure": "Your only caller is a vampire hunter, every night. He's quite nice, actually. He's also writing down your address.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "money": "+S"},
            "sets": {"income": 10},
            "failure_sets": {"income": 8}
        },
        {
            "label": "Night security guard",
            "description": "Quiet. Dark. Perfect.",
            "success": "You catch three burglars in your first week just by appearing behind them. They go straight to the police and confess everything.",
            "failure": "The museum's mummy keeps trying to make friends. It's exhausting.",
            "checks": {"health": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "money": "+S"},
            "sets": {"income": 8},
            "failure_sets": {"income": 8}
        },
        {
            "label": "Live off your centuries of savings",
            "description": "You were very good with money in 1720.",
            "success": "You find an old bank account with compound interest from 1720. You never need to work again.",
            "failure": "The bank account was in a currency that hasn't existed for 200 years. You get £3 and a commemorative mug.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+L", "stress": "-S"},
            "failure_effects": {"happiness": "-S"}
        }
    ]
}
