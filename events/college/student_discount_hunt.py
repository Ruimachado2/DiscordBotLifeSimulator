# The Student Discount Hunt

EVENT = {
    "id": "college_student_discount_hunt",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The Student Discount Hunt",
    "description": (
        "You have discovered that you can get ten per cent off almost anywhere "
        "if you show your student card. You have been carrying it in your hand "
        "for three days.\n\n"
        "You asked for a discount at a funeral directors yesterday. It did not "
        "go well."
    ),
    "options": [
        {
            "label": "Ask for a discount everywhere",
            "description": "Ten per cent is ten per cent.",
            "critical_success": "A baker gives you half off and a free bun. A cinema lets you in free. You come home with a full bag and a very smug face.",
            "success": "Several shops oblige. By the end of the day you've saved a respectable amount.",
            "mild_success": "A couple of places say yes, and one says 'Sorry love, we are a bank.'",
            "mild_failure": "Most of the discounts are on things you do not need.",
            "failure": "You spend more than you save buying things just to use the card.",
            "critical_failure": "You ask a market stall holder for a discount on a single grape. The stall holder remembers you for years.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["declared_dead"]},
                    "success": "You try the funeral directors again, as a returning customer. They give you ten per cent off, for next time.",
                    "failure": "The funeral directors check your records and ask what you're doing walking about. No discount.",
                },
            ],
        },
        {
            "label": "Research the best deals first",
            "description": "A sensible plan, a spreadsheet and snacks.",
            "critical_success": "Your spreadsheet finds a deal on everything and you save an enormous amount. Your friends ask you to do their shopping.",
            "success": "You find three excellent offers and a free pizza night. A very good afternoon.",
            "mild_success": "Your plan is solid but the deals end on Tuesday. It saves a little.",
            "mild_failure": "The research takes so long that every deal is gone by the time you finish.",
            "failure": "Your spreadsheet crashes and you lose six hours of work and a biscuit.",
            "critical_failure": "The deal you chose requires a membership. The membership is forty pounds.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+XS", "stress": "-S"},
        },
        {
            "label": "Ignore discounts and live",
            "description": "Pay full price like a free person.",
            "critical_success": "You treat yourself to a lovely day and feel like an adult. Somehow it feels like it was worth every penny.",
            "success": "You pay full price for a good coffee and enjoy it hugely.",
            "mild_success": "It costs a bit more, but you don't have to ask anybody anything.",
            "mild_failure": "You pay full price and then see the discount sign on the way out.",
            "failure": "You overspend because you feel guilty about not using your card. A real waste.",
            "critical_failure": "You find the discount code you needed in the bin outside, on the receipt of the person ahead of you.",
            "checks": {"stress": -1},
            "effects": {"money": "-XS", "happiness": "+M"},
        },
        {
            "label": "Share the trick with your friends",
            "conduct": "kind",
            "key": "share_the_trick_with_your_flatmates",
            "description": "Together, we save.",
            "critical_success": "Your friends start a discount club and a shared kitty. Everyone eats well for a month.",
            "success": "Your friends are delighted. A few pizza nights are now much cheaper.",
            "mild_success": "Two friends try it and one is told off for asking in a church.",
            "mild_failure": "Your friends take it too far and ask a barber for a student discount on a single hair.",
            "failure": "One friend uses your card as theirs and runs up a hefty tab of 'discounted' items.",
            "critical_failure": "A friend is barred from the local chippy for arguing about ten per cent of a single chip.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "money": "+XS"},
        },
    ],
}
