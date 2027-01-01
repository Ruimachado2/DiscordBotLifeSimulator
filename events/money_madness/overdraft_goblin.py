# The Overdraft Goblin

EVENT = {
    "id": "money_overdraft_goblin",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"money": {"max": 0}},
    "title": "The Overdraft Goblin",
    "description": (
        "Your bank has sent someone round about your overdraft. He is a goblin, about "
        "knee height, in a pinstripe suit, and he has made himself at home on your sofa. "
        "He says he'll stay until the account is 'back in the black'.\n\n"
        "He's eaten all your biscuits and is now looking at your toaster."
    ),
    "options": [
        {
            "label": "Make a budget with him",
            "description": "He's an expert. Probably.",
            "critical_success": "The goblin is a genius with spreadsheets. In one evening he finds savings you never knew existed. He leaves a gold coin as a tip.",
            "success": "Together you make a sensible budget. The goblin nods approvingly and eats one fewer biscuit.",
            "mild_success": "The budget works, though it includes a 'goblin allowance' of three biscuits a day.",
            "mild_failure": "The budget is written in goblin. You understand nothing, but sign it anyway.",
            "failure": "The goblin's budget says to sell your fridge. He's already arranged a buyer. It's his cousin.",
            "critical_failure": "The goblin's budget is mostly charges for his time. Your overdraft is now deeper and has a goblin in it.",
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"money": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Make friends with him",
            "description": "Everyone's softer after a cup of tea.",
            "critical_success": "You and the goblin bond over a love of crosswords. He 'loses' your file at the bank. You're best friends now.",
            "success": "The goblin warms to you. He tells the bank you're 'a good egg' and they give you more time.",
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
            "mild_success": "The goblin leaves, but takes the toaster as 'interest'.",
            "mild_failure": "The goblin sits at the end of your bed reading the bank's terms and conditions aloud.",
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
