# The Biscuit Rota

EVENT = {
    "id": "work_biscuit_rota",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Biscuit Rota",
    "description": (
        "A new laminated sign has gone up in the kitchen. It says BISCUIT RESPONSIBILITY ROTA, and "
        "this week the name next to it is yours. The office expects a tin of proper biscuits by "
        "Wednesday, and has opinions about what counts.\n\n"
        "Last month a person bought the wrong custard creams and was never really forgiven."
    ),
    "options": [
        {
            "label": "Buy a premium assortment",
            "description": "Go big. Go chocolate.",
            "critical_success": "The tin is so good that people queue, thank you by name, and put a gold star next to your name on the rota. It will stay there.",
            "success": "The biscuits are a huge hit and your name is spoken softly in the kitchen for days.",
            "mild_success": "Most people like them, though one person says the ginger nuts are 'a bit much'.",
            "mild_failure": "The posh biscuits cost more than you meant, and the one with the jam gets eaten by someone who doesn't like jam.",
            "failure": "The biscuits are gone by ten o'clock because somebody took six. You get the blame for 'not buying enough'.",
            "critical_failure": "There's a nut in the shortbread and you did not read the label. The office is very kind about it, but it's the sort of kindness that stays with you.",
            "checks": {"social": 1, "money": 1},
            "effects": {"social": "+M", "money": "-S"},
        },
        {
            "label": "Bake your own",
            "description": "How hard can it be?",
            "critical_success": "Your flapjacks are so good the boss asks for the recipe and the cleaner takes a second one home.",
            "success": "The biscuits are slightly lopsided but delicious. People say 'did you really make these?' in a way you take as a compliment.",
            "mild_success": "They taste fine if you don't look at them. Nobody looks at them.",
            "mild_failure": "They come out as one single giant biscuit. You cut it into wedges and call it shortbread.",
            "failure": "They are, technically, biscuits, but you could use them as coasters. Some people try.",
            "critical_failure": "The smoke alarm goes off at 7 am and the building is evacuated, which is a lot of fuss for one biscuit.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": "+S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "experiences": [
                            "master_baker",
                        ],
                    },
                    "critical_success": "A master baker does the biscuit rota. Grown adults weep. The rota is retired in your honour.",
                    "success": "Your biscuits are perfect, naturally. Someone from another floor transfers departments to be near them.",
                    "mild_success": "Even a master baker has off days: a bit brown, still the best tin this year.",
                    "failure": "The whole office expected miracles from a master baker. One burnt corner and there's talk.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_elders_indoors",
                                "option": "bake_them_something",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "Your tin once came back empty from a whole row of Folding Chair Elders. The office is a soft crowd after that.",
                    "failure": "The office isn't as patient as the Elders. They don't chew slowly and nod. They just put them down.",
                },
            ],
        },
        {
            "label": "Swap with someone",
            "description": "A favour for a favour.",
            "critical_success": "Nobody minds and the swap goes so well that Margaret buys you coffee for a month in gratitude.",
            "success": "A colleague takes your week for a lunch you owe them. The ledger is quietly balanced.",
            "mild_success": "You swap, but you have to cover three of their weeks in return. It's worth it.",
            "mild_failure": "You swap and the other person forgets. You discover the empty tin on Wednesday and apologise to everyone.",
            "failure": "The swap is overheard and the rota is rewritten with your name in capitals.",
            "critical_failure": "The rota is photocopied and sent round with a note about people who 'trade favours with biscuits'. It is a scandal, of the smallest sort.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "money_lost": {"success": "-XS"},
        },
        {
            "label": "Bring in a single digestive",
            "description": "Technically a biscuit.",
            "critical_success": "The single digestive is received as art. It is framed, in a way, and somebody puts it on a plinth.",
            "success": "People laugh, you laugh, and the rota is quietly abandoned for the rest of the month.",
            "mild_success": "A few people find it funny. One person eats it with great ceremony.",
            "mild_failure": "Nobody laughs. Somebody eats it while looking at you.",
            "failure": "The boss comes in, sees the lone digestive, and puts a note in your file under 'attitude'.",
            "critical_failure": "The digestive breaks in two on the way out of the packet, which is considered an omen. People treat you carefully for a week.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
        },
    ],
}
