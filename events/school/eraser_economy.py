# The Eraser Economy

EVENT = {
    "id": "school_eraser_economy",
    "stages": ["teen"],
    "title": "The Eraser Economy",
    "description": (
        "Somebody in Year Eleven has declared that scented erasers are now "
        "currency. A strawberry one buys you a seat at lunch. A pineapple one "
        "buys you a homework answer. Nobody knows who put the pineapple in "
        "charge.\n\n"
        "You have one slightly chewed rubber and a rising sense of panic "
        "about interest rates."
    ),
    "options": [
        {
            "label": "Corner the market",
            "description": "Buy up every strawberry one you can find.",
            "critical_success": "You own every strawberry eraser in the school. The pineapple kid personally asks if you'd like to sit on the board.",
            "success": "You hoard the strawberry ones and sell at a tidy profit. Half the year group owes you a favour and a pencil case.",
            "mild_success": "You corner a small corner of the market. It is a very small corner, but it smells lovely.",
            "mild_failure": "You buy a pile of erasers just as someone discovers they're only worth anything while they're scented. Yours smell faintly of damp.",
            "failure": "The market crashes after a rumour that pineapple is out. You are left holding forty strawberries and nobody to give them to.",
            "critical_failure": "The whole economy collapses overnight and, for some reason, it's blamed on you. You are sent to coventry and your rubbers are confiscated.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-XS", "failure": "-XS", "mild_failure": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "school_tuck_shop_bank"}],
                        "not_happened": [
                            {"event": "school_tuck_shop_bank", "option": "tell_a_teacher_about_it"},
                            {"event": "school_tuck_shop_bank", "option": "eat_the_evidence"},
                        ],
                    },
                    "success": "An old hand from the fruit pastille crisis, you hoard the strawberry ones and sell at a tidy profit.",
                    "mild_success": "People remember you from the playground bank and watch your every trade. You still come out ahead.",
                    "failure": "Nobody who lost pastilles in the bank run will buy from you. You are left holding forty strawberry erasers.",
                }
            ],
        },
        {
            "label": "Print your own erasers",
            "description": "Draw them on paper. Add a smell.",
            "critical_success": "Your paper erasers, scented with the vanilla essence from home, are declared legal tender by the pineapple kid. You are practically the bank of England.",
            "success": "Your hand-drawn erasers pass for the real thing, and you spend a week eating very well at lunch.",
            "mild_success": "A few people accept your paper erasers, mostly out of pity.",
            "mild_failure": "The paper erasers are accepted until it rains. Then they are accepted by nobody.",
            "failure": "You are caught forging currency by a Year Seven with a magnifying glass. It's very embarrassing.",
            "critical_failure": "The pineapple kid holds a trial in the canteen. You are found guilty of fraud, and sentenced to carry everyone's bags for a month.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "+XS"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Refuse to take part",
            "description": "Stay out of the rubber business.",
            "critical_success": "Your refusal is so calm and dignified that three other people follow you. You are the leader of the Barter Free movement, and it's lovely.",
            "success": "You hold your ground and tell everyone currency should be money. Several people admit they secretly agree.",
            "mild_success": "You keep your head down and keep your sandwich. Nobody respects you, but nobody bothers you either.",
            "mild_failure": "Without erasers you can't buy a seat at lunch, and you eat on the floor next to the bins.",
            "failure": "You are declared an economic outsider and nobody trades with you for a week, including the dinner ladies.",
            "critical_failure": "You are sat next to the pineapple kid and given a stern lecture on monetary policy. It takes the entire lunch hour.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-S", "social": "+S"},
        },
        {
            "label": "Report it to a teacher",
            "description": "Tell them there's an illegal economy.",
            "critical_success": "The teacher is so pleased she gives you a certificate for 'Good Citizenship' and confiscates the pineapple. The school makes a fuss of you.",
            "success": "The teacher bans all erasers at once. You are quietly thanked by the kids who owed erasers.",
            "mild_success": "The teacher nods and says she'll look into it. She doesn't, but you feel better.",
            "mild_failure": "The teacher says erasers aren't an economy, and also that you're a snitch, in that order.",
            "failure": "The teacher confiscates your one chewed rubber as evidence. You are now officially in the black market.",
            "critical_failure": "The teacher announces it to the whole class, with your name. You are called Rubber Grass for the rest of term.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"social": "-M"},
        },
    ],
}
