# The Flatpack Coffin
# Your old coffin has finally given up. The new one comes in a box.

EVENT = {
    "id": "vamp_flatpack_coffin",
    "forms": ["vampire"],
    "title": "The Flatpack Coffin",
    "description": (
        "Your second-hand coffin (three hundred years old, two careful "
        "owners) has a hole in the bottom. You "
        "order a new one from a catalogue. It arrives in a box marked "
        "'EASY ASSEMBLY: 15 MINUTES'.\n\n"
        "There are 412 pieces, a tiny hex key and instructions with no "
        "words, only drawings of a smiling cartoon man. Dawn is in two hours."
    ),
    "options": [
        {
            "label": "Follow the instructions carefully",
            "description": "Step one: lay out all the pieces.",
            "critical_success": "You finish in fourteen minutes. The coffin is perfect, has a cup holder and you have three screws left over, which feels like winning.",
            "success": "Built with time to spare. It's surprisingly comfy.",
            "mild_success": "It's built, but the lid is on upside down. It still keeps the sun out.",
            "mild_failure": "You build a wardrobe somehow. You sleep standing up in it.",
            "failure": "It collapses the moment you lie down. You spend the day under the bed.",
            "critical_failure": "You build it around yourself by accident and can't get out. The postman hears knocking at noon.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "rel_flatpack_wardrobe"}]},
                    "success": "You've met the smiling cartoon person before, during the wardrobe. You know his tricks. Built with time to spare.",
                    "failure": "The cartoon person recognises you from the wardrobe. It collapses the moment you lie down.",
                }
            ],
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-XS"},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": "-M", "stress": "+M"},
        },
        {
            "label": "Ignore the instructions",
            "description": "You're immortal. How hard can it be?",
            "critical_success": "You build something better than the picture: a coffin with a sunroof that only opens at night. Engineers are jealous.",
            "success": "It's not exactly what's in the picture, but it works. It's a coffin. Mostly.",
            "mild_success": "It works, but it rocks like a boat. You get a bit seasick each morning.",
            "mild_failure": "You have one big piece left over. You don't know what it does. You're nervous about it.",
            "failure": "It looks like a coffin, but it's actually a very elaborate shoe rack.",
            "critical_failure": "Dawn arrives and your coffin still has no lid. You were fast asleep. By breakfast there's only a tidy heap of ash and a spare screw.",
            "deadly": "Slept through sunrise in a coffin with no lid",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": -25, "stress": 20},
        },
        {
            "label": "Hire a handyman",
            "description": "A man called Dave says he does 'anything'.",
            "critical_success": "Dave builds it in five minutes, asks no questions and leaves you his card. He also fixes your squeaky gate.",
            "success": "Dave builds it neatly. He only looks at your fangs a little bit.",
            "mild_success": "Dave builds it, but he tells you all about his ex-wife the whole time.",
            "mild_failure": "Dave builds it, then asks why it's coffin-shaped. You say 'bed' unconvincingly.",
            "failure": "Dave opens the curtains to 'get a better look'. You spend the job hiding in the airing cupboard.",
            "critical_failure": "Dave is a hunter on his day off. He recognises you at once, and charges double for the stake he 'forgot' in the hinges.",
            "checks": {"social": 1},
            "effects": {"money": "-M", "stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": -20},
        },
        {
            "label": "Sleep in the box it came in",
            "description": "It's cardboard. It's dark. It's fine.",
            "critical_success": "The cardboard box is the comfiest thing you've ever slept in. You never build the coffin at all.",
            "success": "Surprisingly cosy. You get a good day's sleep.",
            "mild_success": "It's okay, but you wake up with 'THIS WAY UP' printed on your cheek.",
            "mild_failure": "It rains through the window and the box goes soggy. You sleep in a soggy box.",
            "failure": "The recycling men take the box. With you in it. You wake up at the tip.",
            "critical_failure": "You wake up at the recycling centre, flattened and folded, at noon. It's a long, smoky walk home.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": -20, "happiness": "-S"},
        },
    ],
}
