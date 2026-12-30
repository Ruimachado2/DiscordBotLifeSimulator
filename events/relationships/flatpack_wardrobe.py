# The Flat-Pack Wardrobe

EVENT = {
    "id": "rel_flatpack_wardrobe",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Flat-Pack Wardrobe",
    "description": (
        "You and {partner} are building a flat-pack wardrobe together. The "
        "instructions are wordless drawings of a smiling cartoon person. "
        "By page four, the cartoon person is no longer smiling.\n\n"
        "There are 340 pieces, one Allen key, and a single screw left over "
        "that nobody can explain. {partner} is holding the screw like a "
        "grudge."
    ),
    "options": [
        {
            "label": "Follow the instructions to the letter",
            "description": "Step one. Step two. Step stay calm.",
            "critical_success": "The wardrobe is perfect. The doors close with a soft click. {partner} looks at you like you've built a cathedral.",
            "success": "It takes four hours and nobody cries. The wardrobe stands. So does the relationship.",
            "mild_success": "The wardrobe stands, though the doors open on their own at night. You both agree it's charming.",
            "mild_failure": "You build it inside out. The shelves are on the outside. {partner} hangs their coats on it anyway, sulking.",
            "failure": "The finished wardrobe is a bookcase. The instructions were for a bookcase. They have always been for a bookcase.",
            "critical_failure": "The wardrobe collapses as you step back to admire it. Inside it is {partner}, who is unharmed and furious.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "friend_flat_pack_wardrobe"}]},
                    "success": "You've been left holding a bag of spare screws before. This time you count every one. It takes four hours and nobody cries.",
                    "mild_success": "It stands. {partner} asks why you keep counting the screws, and you say 'no reason'.",
                    "mild_failure": "There is one screw left over. You go very pale and take the whole thing apart again.",
                    "failure": "You were so worried about spare screws that you built a bookcase. {partner} is not sympathetic.",
                }
            ],
            "checks": {"intelligence": 1, "stress": -1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
        {
            "label": "Use the big power drill",
            "description": "Why use an Allen key when you have power?",
            "critical_success": "You drill the whole wardrobe together in ten minutes flat. {partner} gives you a round of applause and a cold beer.",
            "success": "The drill makes short work of it. A few extra holes, but it's standing. {partner} is impressed.",
            "mild_success": "It's standing, more or less. There's a hole through the wall into next door's bathroom, but it's small.",
            "mild_failure": "The drill gets away from you and you drill the wardrobe to the floor. It lives there now.",
            "failure": "The drill bounces off a hinge and into your foot. The wardrobe stands proudly as you're driven to hospital.",
            "critical_failure": "You lose an argument with a flat-pack wardrobe and a power drill at the same time.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": "-L"},
            "deadly": "Lost an argument with a flat-pack wardrobe",
            "money_lost": {"mild_success": "-S"},
            "standing": {"mild_success": {"neighbours": "-1"}},
        },
        {
            "label": "Let {partner} take charge",
            "description": "You'll hold things. And nod.",
            "critical_success": "{partner} builds it like a master carpenter. You hold the torch with such devotion that they propose to do the bed frame together next.",
            "success": "{partner} is a natural. You hand them pieces and compliments. It's lovely.",
            "mild_success": "It gets built, though {partner} keeps saying 'no, the OTHER piece' in a voice you've never heard before.",
            "mild_failure": "{partner} gets stuck and blames your holding technique. The wardrobe is half-built and so is the peace.",
            "failure": "{partner} storms off to the pub. You're left alone with 200 pieces and the cartoon man.",
            "critical_failure": "{partner} finishes it, steps inside to check the depth and the door locks behind them. Locksmiths take two days.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-M"},
        },
        {
            "label": "Pay a man to do it",
            "description": "There's a man on the internet. He has a van.",
            "critical_success": "The man builds it in twenty minutes, fixes your boiler, and leaves you a lasagne. {partner} wants to adopt him.",
            "success": "The man builds it perfectly. You and {partner} watch a film while he works. Bliss.",
            "mild_success": "The man builds it fine, but charges extra for the 'emotional damage' of the instructions.",
            "mild_failure": "The man takes your money, looks at the instructions, says 'not this one, mate', and leaves.",
            "failure": "The man builds it upside down, insists it's right, and you're both too polite to argue.",
            "critical_failure": "The man builds it around himself. He refuses to come out. He lives in your wardrobe now.",
            "checks": {"money": 1},
            "effects": {"money": "-M", "stress": "-L"},
        },
    ],
}
