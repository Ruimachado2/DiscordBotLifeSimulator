# The Overdraft Goblin

EVENT = {
    "id": "money_overdraft_goblin",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"money": {"max": 0}},
    "title": "The Overdraft Goblin",
    "description": (
        "Your bank has sent someone to see you about your overdraft, the money you owe the bank. He is a goblin, about as high as your knee, in a striped suit, and he has made himself comfortable on your sofa. He says he will stay until you no longer owe anything.\n\nHe has eaten all your biscuits and is now looking at your toaster."
    ),
    "options": [
        {
            "label": "Plan your spending with him",
            "key": "make_a_budget_with_him",
            "description": "He's an expert. Probably.",
            "critical_success": "The goblin is brilliant with numbers. In one evening he finds ways to save money that you never knew about. He leaves you a gold coin as a tip.",
            "success": "Together you make a sensible plan for your money. The goblin nods and eats one biscuit fewer.",
            "mild_success": "The plan works, but it includes three biscuits a day for the goblin.",
            "mild_failure": "The plan is written in goblin language. You understand nothing, but you sign it anyway.",
            "failure": "The goblin's plan says to sell your fridge. He has already found a buyer. It's his cousin.",
            "critical_failure": "The goblin's plan is mostly fees for his time. You now owe even more, and you still have a goblin.",
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"money": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Make friends with him",
            "description": "Everyone's softer after a cup of tea.",
            "critical_success": "You and the goblin bond over a love of crosswords. He 'loses' your file at the bank. You're best friends now.",
            "success": "The goblin begins to like you. He tells the bank you're 'a good egg', a nice person, and they give you more time.",
            "mild_success": "The goblin likes you, but still won't leave. He's quite nice company, to be fair.",
            "mild_failure": "The goblin takes your friendship as a sign of weakness and asks for the good biscuits.",
            "failure": "The goblin brings his family round to stay. All eleven of them.",
            "critical_failure": "The goblin moves in permanently and starts charging you rent on your own sofa.",
            "critical_success_sets": {"flags": ["best_friend"], "friend_name": "Goblin"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "You and the goblin bond over a love of crosswords. He 'loses' your file at the bank. You're firm friends now.",
                }
            ],
            "checks": {"social": 1, "happiness": 1},
            "money_lost": {"critical_failure": -160},
            "effects": {"social": "+M", "stress": "-S"},
            "sets": {"gloom": "-1"},
        },
        {
            "label": "Hide under the duvet until he leaves",
            "description": "He can't stay forever. Can he?",
            "critical_success": "The goblin gets bored, writes off your overdraft out of pure pity and leaves. A miracle.",
            "success": "After two days, the goblin gets a call about a more interesting overdraft and leaves.",
            "mild_success": "The goblin leaves, but takes the toaster as an extra payment.",
            "mild_failure": "The goblin sits at the end of your bed reading the bank's rules aloud.",
            "failure": "The goblin gets under the duvet too. He has very cold feet.",
            "critical_failure": "You hide so long the goblin changes the locks. You're now the one staying at his place.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"mild_success": "-XS"},
            "money_gained": {"critical_success": "+L"},
        },
    ],
}
