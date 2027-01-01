# The Tax Dragon

EVENT = {
    "id": "money_dragon_tax_return",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Tax Dragon",
    "description": (
        "Your tax return has been selected for inspection. The inspector arrives at your "
        "door: an enormous green dragon in reading glasses, carrying a clipboard in one claw. "
        "She ducks into your kitchen, sits on the floor and asks about your receipts.\n\n"
        "Her nostrils are smoking slightly. She seems to be in a mood."
    ),
    "options": [
        {
            "label": "Show her every receipt",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "admin_dragon_tax_audit"}]},
                    "success": "She has Mr Smouldersby's file on you, slightly scorched. Your receipts beat it easily. She stamps your form and leaves without setting anything alight.",
                    "mild_success": "She reads Mr Smouldersby's notes aloud, sighs, and lets you through with a small penalty for 'history'.",
                    "failure": "Mr Smouldersby's notes on you run to nine pages. She finds the same mistake he would have, and singes your eyebrows on his behalf.",
                }
            ],
            "description": "Shoeboxes. Carrier bags. A biscuit tin.",
            "critical_success": "Your receipts are so complete the dragon purrs. She finds you've overpaid for years and gives you a big refund.",
            "success": "The dragon is satisfied. She stamps your form with a sooty claw and leaves without setting anything alight.",
            "mild_success": "She accepts most of it. She eats the receipt for the kebab, which seems fair.",
            "mild_failure": "Half the receipts have faded to blank. The dragon breathes on them to 'help'. They're ash now.",
            "failure": "The dragon finds a mistake on page four. She fines you and singes your eyebrows as a warning.",
            "critical_failure_effects": {"stress": 35},
            "critical_failure": "The dragon finds a receipt for a dragon-slaying course you did for a laugh in 2015. Things go very quiet.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "stress": "-M"},
            "failure_effects": {"money": "-S", "stress": 20},
        },
        {
            "label": "Offer her a cup of tea",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "admin_dragon_tax_audit", "option": "offer_him_a_shiny_thing"}
                        ]
                    },
                    "success": "'I hear you offer inspectors shiny things,' she says. You offer only tea, loudly and for the record. She approves, and lets a few things slide.",
                    "failure": "'I hear you give inspectors presents,' she says, eyeing the mixing bowl. You've also used the last of the milk. Things get frosty, then very warm.",
                }
            ],
            "description": "A big cup. The biggest you've got.",
            "critical_success": "The dragon loves your tea so much she declares your tax affairs 'in excellent order' and visits every Sunday after.",
            "success": "The dragon relaxes over a mixing bowl of tea and lets a few things slide. You part on good terms.",
            "mild_success": "She likes the tea but not the biscuits. The inspection goes on, a little friendlier.",
            "mild_failure": "The tea is too hot. Dragons can't stand it too hot, oddly. She's not pleased.",
            "failure": "You use the last of the milk. Dragons take milk. Things get frosty, then very warm.",
            "critical_failure": "The dragon calls your tea 'weak' and it is noted in your official file forever.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "social": "+S"},
        },
        {
            "label": "Claim she's a business expense",
            "description": "Bold. Technically creative.",
            "critical_success": "The dragon is so impressed by your nerve she agrees. You claim her back on your taxes and she claims you on hers.",
            "success": "The dragon laughs a long smoky laugh and lets you off with a warning. A rare thing.",
            "mild_success": "She considers it, then refuses, but admires the attempt. No fine.",
            "mild_failure": "The dragon doesn't get the joke. She writes it down as 'attempted tax fraud (dragon)'.",
            "failure": "The dragon doubles your bill and adds a fee for 'wasting her afternoon'.",
            "critical_failure": "The dragon books you in for an inspection every year for the rest of your life.",
            "checks": {"intelligence": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"money": "+L", "happiness": "+M"},
            "failure_effects": {"money": "-S", "stress": 20},
        },
        {
            "label": "Argue your expenses to her face",
            "description": "Those crisps were for business. Stand firm.",
            "critical_success": "Your argument is so strong the dragon backs down and apologises. You become the only person she's ever lost to.",
            "success": "You stand your ground and the dragon grudgingly accepts every claim. You've never felt braver.",
            "mild_success": "She accepts most of it, but your fringe is now a bit shorter than it was.",
            "mild_failure": "The dragon roars and you agree to everything she says, mostly to keep your eyebrows.",
            "failure": "The argument heats up, then so does the kitchen. You'll need new cupboards and some new skin.",
            "critical_failure": "The dragon says 'I'll stop you there' and does.",
            "checks": {"social": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"money": "+L", "happiness": "+L"},
            "failure_effects": {"health": -30},
            "deadly": "Toasted by a dragon over a disputed expense claim",
            "money_lost": {"failure": "-M", "mild_failure": "-S"},
        },
        {
            "label": "Offer her the golden idol",
            "description": "Dragons like shiny. This is very shiny.",
            "critical_success": "She curls round it, purring like a furnace, and writes you a refund out of sheer good mood.",
            "success": "Her eyes go enormous. Your return is, she finds, immaculate. The idol leaves with her.",
            "mild_success": "She takes it and lets most things slide.",
            "mild_failure": "'That,' she says, 'belongs to a museum.' She bags it as evidence and writes you a fine.",
            "failure": "Bribing a dragon works less often than you'd hope. She keeps the idol and bills you as well.",
            "critical_failure": "She recognises it from a police poster and singes the lot.",
            "conditions": {"flags": ["item_golden_idol"]},
            "effects": {"stress": "-L", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-item_golden_idol"]},
            "failure_sets": {"flags": ["-item_golden_idol"]},
            "money_lost": {"mild_failure": "-S", "failure": "-M", "critical_failure": "-L"},
        },
    ],
}
