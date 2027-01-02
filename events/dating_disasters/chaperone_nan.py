# Nan Is Coming Too

EVENT = {
    "id": "date_chaperone_nan",
    "stages": ["teen", "young_adult"],
    "conditions": {"partner": "single", "living": "parents"},
    "title": "Nan Is Coming Too",
    "description": (
        "You've got a date at the cinema. Your nan has heard about it.\n\n"
        "Your nan is coming. She has her coat on. She has packed "
        "sandwiches for three, a flask, and a notebook titled 'Questions "
        "For The Young Person'."
    ),
    "options": [
        {
            "label": "Let Nan sit between you",
            "description": "It's easier than arguing.",
            "critical_success": "Nan and your date get on so well that she knits them a jumper by the end of the film. Your date asks you out again just to see her. You start dating.",
            "success": "Nan likes your date, and says so loudly, during the film. It's very embarrassing, and it works. You start dating.",
            "mild_success": "Nan asks your date about their plans for the future during the trailers. They answer well. A second date is agreed, Nan included.",
            "mild_failure": "Nan falls asleep on your date's shoulder and snores through the whole film. Your date is too polite to move, and never calls.",
            "failure": "Nan asks your date if they have 'good teeth' and checks. The date ends very fast.",
            "critical_failure": "Nan and your date get into a heated argument about the plot. Your date now goes to bingo with Nan every week. You are not invited.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Sneak out of the house",
            "description": "Out of the bathroom window, Nan-free.",
            "critical_success": "You slip out unseen and have a lovely date. When you get home, Nan winks and says she did the same in 1962.",
            "success": "You escape and have a lovely time. Nan is waiting up when you get home, but only to ask for details.",
            "mild_success": "You escape, but Nan appears three rows behind you in the cinema halfway through. She waves.",
            "mild_failure": "You get stuck in the bathroom window. Nan feeds you a sandwich while you wait for the fire brigade.",
            "failure": "Nan is already on the other side of the window, in her coat, holding the flask.",
            "critical_failure_effects": {"health": -20},
            "critical_failure": "You climb out of the window and land in Nan's prize roses. She talks about it at every family gathering for the rest of her life.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-S", "happiness": "-S"},
        },
        {
            "label": "Set Nan up on a date too",
            "description": "There's a lovely old man at the bus stop.",
            "critical_success": "Nan and the man from the bus stop fall madly in love. They're too busy to chaperone anyone, ever again.",
            "success": "Nan has a great time with the man from the bus stop and leaves you entirely alone. Everyone wins.",
            "mild_success": "Nan's date goes well, but they sit right behind you and keep shushing you.",
            "mild_failure": "Nan's date is the cinema manager, and she has him kick you out for talking.",
            "failure": "Nan's date turns out to be your date's grandad. It gets very complicated very quickly.",
            "critical_failure": "Nan gets engaged during the film. The rest of the evening is about her. The next six months are about her too.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Cancel and stay in with Nan",
            "description": "Cards, biscuits and gossip.",
            "critical_success": "Nan teaches you poker, wins forty pounds off you, then gives it back with dating advice that is honestly excellent.",
            "success": "You have a cosy evening of cards and biscuits. Nan tells you shocking stories about the war.",
            "mild_success": "A nice night in, though Nan cheats at cards and isn't even subtle about it.",
            "mild_failure": "Nan spends the evening telling you everyone she knows is married by your age. Everyone.",
            "failure": "Nan invites your date round instead and shows them your baby photos. All of them. Including the bath ones.",
            "critical_failure": "Nan invites your date round, then your whole family, then the neighbours. It's a party. It's all about you.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "family_gravy_secret", "option": "confront_nan_kindly"}
                        ]
                    },
                    "critical_success": "Nan says anyone who knows about the gravy tin deserves the good stories. She tells you about the sailor. You will never look at her the same way again.",
                    "success": "You have a cosy evening of cards and biscuits. 'Seeing as you know about the cow,' says Nan, and tells you something far worse.",
                    "mild_success": "Cards and biscuits. Nan keeps checking you haven't told anyone about the tin.",
                    "mild_failure": "Nan beats you at cards for three hours, as punishment for the gravy business.",
                }
            ],
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "standing": {"critical_failure": {"neighbours": "+1"}},
        },
    ],
}
