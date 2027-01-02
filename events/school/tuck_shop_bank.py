# The Playground Bank

EVENT = {
    "id": "school_tuck_shop_bank",
    "stages": ["teen"],
    "title": "The Playground Bank",
    "description": (
        "Somebody in Year 11 has started accepting fruit pastilles as money. There are exchange rates. There is a vault, which is a pencil case. This morning people heard there might be no more sherbet, and everyone rushed to empty the bank.\n\nEverybody is looking at you, because your bag is full of sweets."
    ),
    "options": [
        {
            "label": "Invest in sherbet",
            "description": "Buy cheap, sell when people panic.",
            "critical_success": "You buy up the sherbet so cleverly that the pencil-case vault is renamed after you. A teacher asks, faintly, whether this counts as maths.",
            "success": "The price of sherbet triples by lunch. You walk out with pockets full of pastilles and a reputation for foresight.",
            "mild_success": "You make a small profit, mostly in strawberry laces, which are not worth much.",
            "mild_failure": "The sherbet shortage turns out to be a rumour about a different sherbet. You break even and feel foolish.",
            "failure": "The market crashes at break. You are left holding forty sherbet dips and an angry queue.",
            "critical_failure": "The bank collapses and you are named as the cause on the toilet door. The sherbet is sticky in every pocket you own.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "money_lost": {"critical_failure": "-S", "failure": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "school_eraser_economy", "option": "corner_the_market"}
                        ]
                    },
                    "success": "You learned plenty from the eraser market. The price of sherbet triples by lunch and you're out before anyone notices.",
                    "mild_success": "Your eraser instincts serve you fairly well. A modest haul of pastilles.",
                    "failure": "It's the pineapple crash all over again. You are left holding forty sherbet dips and an angry queue.",
                }
            ],
        },
        {
            "label": "Open a rival bank",
            "description": "Competition is healthy. Hopefully.",
            "critical_success": "Your rival bank offers one free gobstopper to new customers and the old bank folds by Thursday. You are very modest about it.",
            "success": "Half the school switches to your bank for the gobstopper deal. The Year 11 shrugs and calls you 'a worthy competitor'.",
            "mild_success": "A few loyal customers move over. It's a small bank, but it's honest, and the pencil case is bigger.",
            "mild_failure": "Your bank has a sensible rate of exchange and no customers. Nobody trusts a bank that doesn't smell of sherbet.",
            "failure": "A Year 7 who read about it once says both banks are a money cheating trick.",
            "critical_failure": "A teacher confiscates both banks, both vaults and, for some reason, your actual lunch.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Eat the evidence",
            "description": "Sweets are sweets. You are hungry.",
            "critical_success": "You eat all your sweets in one lunch hour. It is the best lunch of your life and the market is somehow improved.",
            "success": "A lovely sugar rush. Nobody can accuse you of hoarding if you've eaten it.",
            "mild_success": "You eat most of it. Your teeth hurt, but your conscience is clear.",
            "mild_failure": "You eat so much that you have to lie down in the library and think about your decisions.",
            "failure": "You feel sick in double maths, and the supply teacher gives you a bucket and a lecture on diet.",
            "critical_failure": "You are sick on the vault. The vault is a pencil case. Everyone lost everything.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Tell a teacher about it",
            "description": "Somebody should regulate this.",
            "critical_success": "The head teacher is delighted to learn that somebody in Year 10 is watching over the school's banks and gives you a badge that says 'Bank Inspector'.",
            "success": "The bank is closed down politely, with a letter home about sweets. Nobody traces it to you.",
            "mild_success": "The bank is closed, then quietly reopens in the bike sheds. You are not thanked, and not caught either.",
            "mild_failure": "The teacher says 'what a lovely game' and does nothing. The Year 11 hears about the attempt.",
            "failure": "The bank hears about it immediately. You are cut off from sweets for the foreseeable future.",
            "critical_failure": "The teacher thinks you are behind it all and takes your sweets. To get your good name back, you have to hand over a bag of humbugs too.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "intelligence": "+XS"},
            "failure_effects": {"social": "-S"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
